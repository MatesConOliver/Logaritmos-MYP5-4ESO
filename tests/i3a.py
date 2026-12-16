"""From repo root: python3 tests/i3a.py [--screens DIR]. Chromium, no server."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright
from migration_expectations import migrated_prep

parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
url = 'https://offline.test/logaritmosMYP5.html'
html = (root / 'logaritmosMYP5.html').read_text()


# The oracle receives the problem rendered in the browser, never JS expected
# fields, parameters, normalised keys or solutions.
def number(e):
    if e.tag == 'mn':
        return F(e.text.replace(',', '.'))
    if e.tag == 'mrow':
        return arithmetic(list(e))
    if e.tag == 'mfrac':
        return number(e[0]) / number(e[1])
    assert e.tag == 'msup'
    return number(e[0]) ** int(number(e[1]))


def arithmetic(nodes):
    if len(nodes) == 1:
        return number(nodes[0])
    x, y = number(nodes[0]), number(nodes[2])
    return {'+': x+y, '·': x*y}[nodes[1].text]


def monomial(nodes, scale=F(1)):
    """Flatten a product, quotient, power or radical to signed exponents."""
    for e in nodes:
        if e.tag == 'mi':
            yield e.text, scale
        elif e.tag == 'mfrac':
            yield from monomial([e[0]], scale)
            yield from monomial([e[1]], -scale)
        elif e.tag == 'msup':
            yield from monomial([e[0]], scale*number(e[1]))
        elif e.tag in ('mroot', 'msqrt'):
            yield from monomial([e[0]], scale/(number(e[1]) if e.tag == 'mroot' else 2))
        elif e.tag == 'mrow':
            yield from monomial(e, scale)
        else:
            assert e.text == '·'


def logs(math):
    """Read each coefficient, base and parenthesised argument in display order."""
    sign, factor = 1, F(1)
    stream = iter(math)
    for el in stream:
        if el.tag == 'mo':
            if el.text in ['−', '+']:
                sign = -1 if el.text == '−' else 1
            else:
                assert el.text in ['=', '·']
        elif el.tag in ('mfrac', 'mn'):
            factor = number(el)
        elif el.tag == 'msub':
            assert el[0].text == 'log'
            row = next(stream)
            assert row[0].text == '(' and row[-1].text == ')'
            yield sign*factor, number(el[1]), row[1:-1]
            factor = F(1)
        else:
            assert el.text == 'log' and next(stream).text == '('
            arg = []
            for node in stream:
                if node.text == ')':
                    break
                arg.append(node)
            yield sign*factor, F(10), arg
            factor = F(1)


def exponent(b, x):
    # Test half-integer powers by squaring positive arguments, without floats.
    assert b > 0 and b != 1 and x > 0
    return next(F(i, 2) for i in range(-20, 21) if b**i == x*x)


def factorisation(x):
    powers = []
    for prime in (2, 3, 5):
        e = 0
        while x.numerator % prime == 0:
            x /= prime
            e += 1
        while x.denominator % prime == 0:
            x *= prime
            e -= 1
        powers.append(e)
    assert x == 1
    a, b, c = powers
    return a-c, b, c


def argument_total(row):
    x = F(1)
    for coeff, base, arg in row:
        assert base == row[0][1] and abs(coeff) == 1
        x *= arithmetic(arg)**int(coeff)
    return x


def oracle(kind, markup, transfer):
    doc = ET.fromstring('<div>'+markup+'</div>')
    cases = [list(logs(m)) for m in doc.iter('math')]
    row = cases[0]
    if kind == 'bases':
        methods = ['merge' if a[1] == b[1] else 'split' for a, b in cases]
        assert sorted(methods) == ['merge', 'split']
        return methods
    if kind in ('product', 'quotient'):
        arg, = [r[2] for r in row]
        if kind == 'product':
            assert arg[1].text == '·'
            return [arg[2].text, '+', arg[0].text, 'no']
        assert arg[0].tag == 'mfrac'
        return [arg[0][0][0].text, '−', arg[0][1][0].text]
    if kind in ('sum', 'difference'):
        a, b = row
        assert a[1] == b[1] and b[0] == (1 if kind == 'sum' else -1)
        x, y = a[2][0].text, b[2][0].text
        return [y, '·', x] if b[0] == 1 else [x, '÷', y]
    if kind in ('extract', 'integer', 'fraction', 'root'):
        (coeff, _, arg), = row
        (_, degree), = monomial(arg, coeff)
        if kind in ('extract', 'root'):
            assert coeff == 1
            return ['coef', str(degree)]
        return ['root', str(1/degree)] if kind == 'fraction' else ['power', str(degree)]
    if kind in ('expand', 'roots', 'nested', 'reduce', 'fractions'):
        table = {}
        for coeff, base, arg in row:
            assert base == 10
            for letter, degree in monomial(arg, coeff):
                assert letter not in table
                table[letter] = degree
        assert len(table) == (4 if kind == 'nested' else 3)
        assert (len(row) == 1) == (kind in ('expand', 'roots', 'nested'))
        ans = ['many' if len(row) == 1 else 'one']
        for letter, degree in reversed(table.items()):
            # Deliberately reverse the terms and enter unreduced fractions.
            ans.extend(['p' if degree > 0 else 'm', letter,
                        f'{abs(degree.numerator)*2}/{degree.denominator*2}'])
        return ans
    if kind in ('known', 'advanced'):
        given = [F(v.replace(',', '.')) for v in re.findall(r'≈ (\d+[.,]\d+)', doc.find('small').text)]
        assert given == [F('0.3010'), F('0.4771')][:1+(kind == 'advanced')]
        a, b, c = factorisation(arithmetic(row[0][2]))
        assert bool(b) == (kind == 'advanced')
        result = a*given[0] + (b*given[-1]) + c
        return ['2', str(a)] + ([str(b)] if b else []) + [str(c), str(result)]
    if kind == 'repair':
        assert all(base == row[0][1] for case in cases for _, base, _ in case)
        values = list(map(argument_total, cases))
        first = next(i for i in range(1, len(values)) if values[i] != values[i-1])
        assert all(x == values[first] for x in values[first:])
        other = list(logs(ET.fromstring(transfer)))
        assert other[1][0] == row[1][0]
        x = argument_total(other)
        return [str(first)] + (['product', 'mul', '·'] if row[1][0] == 1 else
                               ['quotient', 'div', '÷']) + [str(x), str(exponent(other[0][1], x))]
    a, b = row
    if kind == 'separate':
        assert a[1] != b[1]
        x, y = [exponent(base, arithmetic(arg)) for _, base, arg in row]
        return ['split', str(x), str(y), str(x+b[0]*y)]
    assert kind == 'simplify'
    x = argument_total(row)
    return ['merge' if b[0] == 1 else 'divide', str(a[1]), str(x), str(exponent(a[1], x))]


def check_chains(cases):
    positions, after, transfers = {}, set(), {}
    for v, markup in cases:
        size = len(ET.fromstring(markup).findall('.//math')) - 1
        first = int(v[0])
        assert 1 <= first < size
        positions.setdefault(size, set()).add(first)
        after.add(size-first)
        transfers.setdefault(v[3], set()).add(F(v[-1]))
    assert len(positions) >= 2 and all(len(p) >= 2 for p in positions.values())
    assert len(after) >= 2 and set(transfers) == {'·', '÷'}
    assert min(map(len, transfers.values())) >= 2


def run(browser):
    context = browser.new_context(offline=True, viewport={'width': 1280, 'height': 800})
    errors = []
    context.on('request', lambda req: errors.append(req.url) if req.url != url else None)
    context.route('**/*', lambda route: route.fulfill(body=html, content_type='text/html')
                  if route.request.url == url else route.abort())
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(url)
    js, loc = page.evaluate, page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        assert not errors, errors
        assert js('document.documentElement.scrollWidth <= innerWidth'), name
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=args.screens / (name+'.png'), full_page=True)

    def start(skill, kind, stage=2):
        js("id=>go('skill/'+id)", skill)
        loc('#variant').select_option(skill+'.'+kind)
        click(f'begin/{skill}/{stage}')

    def fill(values, offset=0):
        for i, v in enumerate(values, offset):
            field = loc(f'[data-field="{i}"]')
            if field.evaluate("e=>e.tagName==='SELECT'"):
                field.select_option(v)
            else:
                field.fill(v)

    def submit():
        loc('button[type=submit]').click()

    def shown():
        return oracle(js("bank.get(current().key).id.split('.')[1]"), loc('.problem').inner_html(),
                      loc('fieldset math').first.evaluate('m=>m.outerHTML') if loc('fieldset math').count() else '')

    rows = js("""()=>{
      const rows=[];
      for(const f of families.filter(f=>f.build&&f.skill[0]==='3')){
        const count=f.params.length;
        const reserves=['expand','reduce','roots','fractions','simplify','repair'].includes(f.id.split('.')[1])?40:7;
        for(let n=0;n<count+reserves;n++){
          const a=n<count?instance(f,n):reserveInstance(f,n-count+3);
          if(n<count&&!bank.has(a.key))throw Error(a.key);
          bank.set(a.key,a);
          main.innerHTML=work({key:a.key,stage:2,help:0,answers:a.inputs.map(()=>'')});
          rows.push([a.key,n<count,a.id.split('.')[1],main.querySelector('.problem').innerHTML,
             main.querySelector('fieldset math')?.outerHTML||'',a.tags]);
        }
      }
      return rows;
    }""")
    assert len(set(r[0] for r in rows)) == len(rows) == 394
    assert len(Counter(r[2] for r in rows)) == 19
    solutions = {}
    for key, initial, kind, markup, transfer, tags in rows:
        solutions[key] = oracle(kind, markup, transfer)
        assert tags == ('X' if kind in ('advanced', 'nested') else
                        'ET' if kind in ('product', 'sum', 'quotient', 'difference', 'bases',
                                         'known', 'separate', 'repair', 'simplify') else 'T')
    js("""answers=>{
      for(const [key,v] of Object.entries(answers)){
        const a=bank.get(key);
        if(!correct(assess(a,v)))throw Error(key+': '+v+' / '+assess(a,v));
        for(const [i,f] of a.inputs.entries()){
          const u=v.slice();
          u[i]=f.options?f.options.find(([id])=>id!==v[i])[0]:'-999';
          if(correct(assess(a,u)))throw Error(key+' field '+i);
        }
        for(const lang of ['en','es']){
          state.lang=lang;
          const scratch=document.createElement('div');
          scratch.innerHTML=a.theory(a.params)+lawsTable();
          const solved=[...scratch.querySelectorAll('math')].map(e=>e.textContent);
          scratch.innerHTML=a.prompt(a.params);
          for(const problem of scratch.querySelectorAll('math')){
            if(solved.some(s=>s.includes(problem.textContent)))throw Error('lesson '+key);
          }
        }
      }
    }""", solutions)
    assert sum(r[1] for r in rows) == 63
    print('PASS 63 initial and 331 reserve DOM exercises, rational oracle, labels, fields and examples')
    for initial in (True, False):
        group = [(kind, solutions[key], markup) for key, is_initial, kind, markup, _, _ in rows
                 if initial == is_initial]
        simple = [v for k, v, _ in group if k == 'simplify']
        for route in ['merge', 'divide']:
            results = {F(v[-1]) for v in simple if v[0] == route}
            assert len(results) >= 2
            assert any(F(v[2]) != F(v[1])**2 for v in simple if v[0] == route)
        results = {F(v[-1]) for v in simple}
        assert min(results) < 0 < max(results) and 0 in results and any(e.denominator == 2 for e in results)
        check_chains([(v, markup) for k, v, markup in group if k == 'repair'])
        for kind in ['expand', 'roots', 'reduce', 'fractions']:
            # The oracle reversed the visible terms before filling the template.
            items = [v for k, v, _ in group if k == kind]
            signs = {tuple(reversed(v[1::3])) for v in items}
            assert {row.count('m') for row in signs} == {0, 1, 2}
            assert len({tuple(v[2::3]) for v in items}) >= 2
            if kind in ('reduce', 'fractions'):
                assert any(row[1] == 'm' for row in signs)
                if not initial:
                    assert ('p', 'm', 'p') in signs and any(row[0] == 'm' for row in signs)
            else:
                assert all(list(row) == sorted(row, reverse=True) for row in signs)
            if kind in ('roots', 'fractions'):
                assert {sign for v in items for sign, value in zip(v[1::3], v[3::3])
                        if F(value).denominator > 1} == {'p', 'm'}
    print('PASS R1 diversity of exact values, operations, step positions, signs, roots and denominators')
    assert js("""()=>{
      const test=(name,v,code)=>assess(bank.get([...bank.keys()].find(k=>k.startsWith('laws.'+name+':'))),v).includes(code);
      return test('product',['x','+','y','yes'],'E11')&&test('sum',['x','+','y'],'E12')
       &&test('quotient',['y','−','x'],'E13')&&test('bases',['merge','merge'],'E14')
       &&test('extract',['whole','3'],'E15')&&test('root',['coef','3'],'E16')
       &&test('root',['coef','999'],'scale')&&test('fraction',['power','2/6'],'radicalForm')
       &&test('known',['2','3','1','1,9031'],'E20')&&test('known',['2','3','1','1.90301'],'roundForm')
       &&test('known',['2','3','1','1/0'],'invalid')
       &&correct(assess(available('3.4').find(a=>a.id==='laws.known'),['5','−3','4','1.90300']));
    }""")
    print('PASS E11–E16, E20, ambiguous case, radical form, precision and alternative decomposition')
    page.reload()
    # Begin with a blank profile. Use the same buttons as a first-time learner.
    click('space/3')
    shot('01-espacio')
    click('skill/3.1')
    click('begin/3.1/0')
    assert all(v in loc('.theory').first.inner_text() for v in ['a > 0', 'a ≠ 1', 'positivos'])
    shot('02-producto')
    fill(shown())
    loc('[type=submit]').focus()
    page.keyboard.press('Enter')
    assert js("document.activeElement.dataset.action==='next'&&events().length===1")
    click('next')
    assert js('current().stage===1')
    fill(shown())
    submit()
    click('next')
    assert js("current().stage===2&&!main.querySelector('form>.theory')")
    click('space/3')
    click('workshop/powers')
    assert not loc('[data-w=rule]').count()
    loc('[data-w=prediction]').fill('5')
    click('tryLab')
    loc('[data-w=rule]').select_option('0')
    loc('[data-w=op]').select_option('1')
    loc('[data-w=n]').select_option('5')
    assert not loc('[data-w=rule]').count()
    loc('[data-w=prediction]').fill('−2')
    click('tryLab')
    loc('[data-w=rule]').select_option('1')
    page.reload()
    assert loc('.good').count() == 2
    shot('03-laboratorio')
    for operation, result in [('2', '15'), ('3', '3/5')]:
        loc('[data-w=op]').select_option(operation)
        loc('[data-w=prediction]').fill(result)
        click('tryLab')
        loc('[data-w=rule]').select_option(operation)
        assert loc('.good').count() == 2
    js("go('workshop/strategy')")
    for _ in range(5):
        loc('[data-w=method]').select_option('split')
        loc('[data-w=reason]').select_option('different')
        click('tryLab')
        assert loc('main [role=status]').is_visible()
        click('moreLab')
    js("go('workshop/errors')")
    lab_cases = []
    for i in range(12):
        values = oracle('repair', loc('.problem').inner_html(), loc('fieldset math').evaluate('m=>m.outerHTML'))
        lab_cases.append((values, loc('.problem').inner_html()))
        fill(values)
        click('tryLab')
        page.reload()
        assert loc('.good').count() == 1
        click('moreLab')
    check_chains(lab_cases)
    assert js("events().length===2&&progress(skills['3.4']).level===0")
    print('PASS first visit, keyboard, three stages, workshops, comparison, conclusion and no credit')
    start('3.1', 'bases')
    fill(['merge', 'merge'])
    submit()
    assert js("current().error&&document.activeElement.dataset.field==='0'")
    shot('04-bases')
    page.reload()
    fill(shown())
    submit()
    assert js('!events().at(-1).independent')
    start('3.2', 'root', 1)
    click('help')
    click('help')
    click('help')
    old = js('current().key')
    shot('05-raices')
    click('next')
    assert js("key=>current().key!==key&&bank.get(current().key).id==='laws.root'", old)
    start('3.3', 'roots', 1)
    v = shown()
    fill(v[:6]+['2/'])
    shot('06-desarrollo')
    draft = js('current()')
    click('language')
    page.reload()
    assert js('current()') == draft and js("state.lang==='en'")
    fill(['0.5']+v[7:], 6)
    submit()
    assert js("current().order&&!current().error")
    page.set_viewport_size({'width': 1366, 'height': 768})
    start('3.3', 'fractions')
    v = shown()
    fill(['many']+v[1:])
    submit()
    assert js("!current().error&&!current().order&&main.innerText.includes('Equivalent')")
    fill(['one'])
    fill(v[1:7], 1)
    shot('07-condense')
    fill(v[7:], 7)
    submit()
    assert js('current().order&&events().at(-1).independent')
    shot('08-equivalent')
    click('language')
    start('3.4', 'known')
    fill(['5', '-3', '4', '1,90301'])
    submit()
    assert js("!current().error&&!current().order&&!main.querySelector('[data-calc]')")
    fill(['1,9030'], 3)
    submit()
    assert js("events().at(-1).independent")
    shot('09-datos')
    start('3.4', 'repair')
    v = shown()
    fill(v[:3])
    shot('10-error')
    fill(v[3:], 3)
    submit()
    start('3.3', 'nested')
    fill(shown())
    submit()
    assert js("progress(skills['3.3'],true).independent===1&&progress(skills['3.3']).independent===2")
    shot('11-extra')
    click('tools')
    assert loc('.lawRow').count() == 4 and 'n ≥ 2' in loc('main').inner_text()
    shot('12-tabla')
    print('PASS assisted retry, persistence, language, equivalent forms, precise data and separate extra')
    start('3.3', 'expand')
    fill(['many', 'p', 'y', '2/'])
    saved = js('state')
    click('save')
    with page.expect_download() as download:
        click('export')
    data = json.loads(download.value.path().read_text())
    assert data == js('state')
    saved['route'] = data['route']
    assert saved == data

    def upload(obj):
        loc('#file').set_input_files({'name': 'draft.json', 'mimeType': 'application/json',
                                      'buffer': json.dumps(obj).encode()})

    for broken in ['field', 'lab', 'history']:
        copy = json.loads(json.dumps(data))
        if broken == 'field':
            copy['records'][-1]['answers'][2] = 'not-a-variable'
        elif broken == 'lab':
            copy['workshop']['powers']['n'] = 1
        else:
            copy['records'][0]['answers'][1] = '−'
        js("document.querySelector('#importStatus').textContent=''")
        upload(copy)
        loc('#importStatus').get_by_text('inválido', exact=False).wait_for()
        assert js('state') == saved
    upload(data)
    click('confirm')
    page.reload()
    click('home')
    click('continue')
    assert js('current()') == saved['records'][-1]
    # Exercise progressive migration using a real v3 profile from the approved base.
    old = context.new_page()
    prior = subprocess.check_output(['git', 'show', 'de3baac:logaritmosMYP5.html'], cwd=root)
    old.route(url, lambda route: route.fulfill(body=prior, content_type='text/html'))
    js('localStorage.clear()')
    old.goto(url)
    previous = old.evaluate("""()=>{
      state=fresh();state.lang='en';state.large=true;
      state.labs['1.2'].prediction='2/';
      state.explore['2.3'].first='45';
      const a=available('2.4').find(a=>a.id==='precision.check');
      state.records.push({key:a.key,stage:2,answers:['2','3','42','5','2,326','41,84'],
         calc:['',''],step:2,order:1,checked:true,error:false,help:0,open:false});
      start(available('1.1')[0],1);current().answers[0]='2/';current().help=2;current().error=true;
      start(reserve('2.2.combinedRoots'),2);current().answers[0]='4/';save();
      return state;
    }""")
    old.close()
    page.reload()
    new = js('state')
    assert previous['version'] == 3 and new['version'] == 9
    assert {**previous, 'version': 9, 'prep': migrated_prep(previous), 'world': js('newWorld()'), 'perspective': js('newPerspective()'), 'paths': js('newPaths()'), 'workshop': js('newWorkshop()')} == new
    assert js("reviewResults(bank.get(state.records[0].key),state.records[0]).includes('previousPrecision')")
    print('PASS export, validated import, corrupt data protection, actual main v3 migration including old precision')

    for skill in ['3.1', '3.2', '3.3', '3.4']:
        required = js("""id=>{
          state=fresh();
          for(const a of available(id).filter(a=>!a.source))
            state.records.push({key:a.key,stage:2,answers:a.inputs.map(()=>''),help:3,open:false,
              error:false,checked:false,order:0});
          go('skill/'+id);return skills[id].required
        }""", skill)
        for i in range(len(required)+1):
            click('begin/'+skill+'/2')
            if i == 0:
                click('help')
                click('help')
                click('help')
                first = js('current().key')
                click('next')
                assert js('current().key') != first
            r = js('current()')
            assert r['source'] and not r['help']
            page.reload()
            assert js('current()') == r
            assert shown() == solutions[r['key']]
            fill(shown())
            submit()
            level = 1 if i+1 < len(required) else 2 if i+1 == len(required) else 3
            assert js('id=>progress(skills[id]).level', skill) == level
            assert js('events().length') == i+1
            click('skill/'+skill)
        page.reload()
        assert js("""id=>{
          const p=progress(skills[id]),copy=structuredClone(state);
          if(p.level!==3||p.covered.size!==skills[id].required.length||progress(skills[id],true).level!==(extraVariants[id]?1:0)||progress(skills[id],true).completed)return false;
          copy.records.at(-1).source[1]++;
          try{validate(copy);return false}catch{return true}
        }""", skill)
        print('PASS reserve recovery, coverage, later consolidation, tamper rejection', skill)

    # Compare canonical identities and signed placements independently of ordering.
    assert js("""()=>{
        const sameKey=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
        const a=available('3.3').find(a=>a.id==='laws.roots');
        const v=['many','p','x','+2','m','y','−0,5','p','z','-1'];
        if(!correct(assess(a,v)))return false;
        v[6]='-0.500000000000000000001';
        if(correct(assess(a,v)))return false;
        v[6]='-2';
        if(assess(a,v)[6]!=='E16')return false;
        v[6]='-0.5';v[9]='1';
        if(assess(a,v)[7]!=='E13')return false;
        v[9]='-1';v[5]='x';
        if(!assess(a,v).includes('factor'))return false;
        return sameKey(algebraKey([['x','1/2'],['y','−2']]),algebraKey([['y','-4/2'],['x','.5']]))
          &&sameKey(operandKey('x','y',false),operandKey('y','x',false))
          &&!sameKey(operandKey('x','y',true),operandKey('y','x',true));
    }""")
    print('PASS canonical order, exact sign normalisation, duplicate and denominator errors')
    for skill, variant in [('3.3', 'nested'), ('3.4', 'advanced')]:
        js("""([id,v])=>{
            state=fresh();
            for(const a of available(id).filter(a=>!a.source&&a.tags==='X'))
              state.records.push({key:a.key,stage:2,answers:a.inputs.map(()=>''),help:3,open:false,
                error:false,checked:false,order:0});
            go('skill/'+id)
        }""", [skill, variant])
        for level in [1, 2, 3]:
            start(skill, variant)
            page.reload()
            assert js("!!current().source&&bank.get(current().key).tags==='X'")
            fill(shown())
            submit()
            assert js("id=>progress(skills[id],true).level", skill) == level
            assert js("id=>progress(skills[id]).level===0&&count(core)===0", skill)
        start(skill, variant)
        v = shown()
        v[-1] = '999'
        fill(v)
        submit()
        assert js("id=>current().error&&progress(skills[id],true).level===3", skill)
        print('PASS separate extra recovery, consolidation, no degradation', skill)


    # R2. The same numbers mean different things after changing the strategy.
    page.set_viewport_size({'width': 1280, 'height': 800})
    js("state=fresh();go('home')")
    start('3.4', 'simplify')
    assert shown() == ['merge', '6', '36', '2']
    click('help')
    fill(['split', '6', '36', '2'])
    submit()
    assert js("current().error&&!current().order&&current().help===1")
    assert loc('#msg0').inner_text() == js('tr(messages.exactRoute)')
    assert 'Primer logaritmo' in loc('fieldset').inner_text()

    def suspended():
        assert not loc('fieldset small.ok').count()
        for i in [1, 2, 3]:
            assert not loc(f'#msg{i}').inner_text()
            assert loc(f'[data-field="{i}"]').get_attribute('aria-invalid') == 'false'

    suspended()
    shot('R2-estrategia')
    click('language')
    page.reload()
    suspended()
    assert 'First log value' in loc('fieldset').inner_text()
    assert js('current().error&&current().help===1')
    fill(['merge'])
    assert 'New argument' in loc('fieldset').inner_text()
    assert not loc('#msg0').inner_text() and not loc('#feedback').inner_text()
    fill(['3'], 1)
    submit()
    assert loc('#msg1').inner_text() == js('tr(messages.keepBase)')
    click('language')
    fill(['6'], 1)
    submit()
    assert js("current().order&&!events().at(-1).independent")
    click('next')
    assert js("bank.get(current().key).id==='laws.simplify'&&!current().error&&!current().help")
    assert F(shown()[-1]) < 0
    fill(shown())
    submit()
    assert js("events().at(-1).independent")
    shot('R1-simplificar')
    start('3.4', 'separate')
    v = shown()
    fill(['merge']+v[1:])
    submit()
    suspended()
    assert loc('#msg0').inner_text() == js('tr(messages.E14)')
    fill(v)
    submit()
    assert js("current().order&&!events().at(-1).independent")
    assert js("""()=>{
        const a=available('3.1').find(a=>a.id==='laws.bases');
        return assess(a,['split','split'])[1]==='compatible'
           &&assess(a,['merge','merge'])[0]==='E14';
    }""")

    def exercise(kind, index, stage=2):
        js("""([kind,index,stage])=>{
          state=fresh();
          const f=families.find(f=>f.id==='laws.'+kind);
          const a=instance(f,f.params[index]);
          start(bank.get(a.key),stage);
        }""", [kind, index, stage])

    for index in (3, 4):
        exercise('simplify', index)
        a, b = list(logs(ET.fromstring(loc('.problem').inner_html())))
        v = ['split', str(exponent(a[1], arithmetic(a[2]))),
             str(exponent(b[1], arithmetic(b[2]))), shown()[-1]]
        fill(v)
        submit()
        page.reload()
        assert js('current().order&&events().at(-1).independent')
    print('PASS R2 suspended feedback, changing methods, ES/EN, retained errors, E14 and exact alternatives')

    exercise('repair', 2)
    assert shown()[0] == '3'
    fill(shown()[:3])
    shot('R1-primer-error')
    exercise('repair', 4)
    assert shown()[0] == '2'
    fill(shown()[:3])
    shot('R1-misma-longitud')
    # R3. Check all symbolic families, every stage and both languages with closed hints.
    js("""()=>{
      state=fresh();
      for(const lang of ['es','en']){
        state.lang=lang;
        for(const a of bank.values()){
          if(!['3.1','3.2','3.3'].includes(a.skill)||a.source||a.legacy)continue;
          if(a.skill==='3.1'&&!a.prompt().includes('<mi>x</mi>'))continue;
          for(const stage of [0,1,2]){
            main.innerHTML=work({key:a.key,stage,help:0,open:false,answers:a.inputs.map(()=>'')});
            const note=main.querySelector('form>.assumptions');
            if(!note?.getClientRects().length||!note.innerText.includes(t('factores positivos','positive factors'))
                ||!note.innerText.includes(t('distinta de 1','different from 1')))throw Error(a.key);
            if(a.skill!=='3.3')continue;
            const guide=main.querySelector('.guideSteps');
            if((stage===1)!==!!guide||main.querySelectorAll('[data-field]').length!==a.inputs.length||
               [...main.querySelectorAll('[data-field]')].some(e=>e.disabled||e.value))throw Error('scaffold '+a.key);
            if(stage!==1)continue;
            const expand=a.id==='laws.expand'||a.id==='laws.roots'||a.id==='laws.nested';
            const denominator=expand?!!main.querySelector('.problem mfrac'):
              [...main.querySelectorAll('.problem mo')].some(el=>el.textContent==='−');
            const expected=expand?denominator?t('Observa el denominador','Look at the denominator'):
              t('Solo hay un producto','There is only a product'):denominator?
              t('Busca los términos que restan','Find the terms being subtracted'):
              t('Todos los términos se suman','All terms are added');
            if(!guide.innerText.includes(expected))throw Error(guide.innerText);
          }
        }
      }
    }""")
    exercise('reduce', 1, 1)
    v = shown()
    assert v.count('m') == 2
    fill(v[:4])
    shot('R3-reduccion-guiada')
    fill(v[4:], 4)
    submit()
    assert js('current().order')
    shot('R1-dos-denominadores')
    page.set_viewport_size({'width': 1366, 'height': 768})
    exercise('roots', 2, 1)
    shot('R3-producto')
    exercise('extract', 1)
    assert loc('.problem msup mi').text_content() == 'y' and loc('.problem msup mn').text_content() == '4'
    shot('R3-condiciones')
    print('PASS R3 permanent assumptions in all modes and languages, distinct guides, unfilled fields')

    # Use the actual 407f70a generators to make historical records, including
    # identical source indices with changed content, a draft and a live lab.
    old = context.new_page()
    prior = subprocess.check_output(['git', 'show', '407f70a:logaritmosMYP5.html'], cwd=root)
    old.route(url, lambda route: route.fulfill(body=prior, content_type='text/html'))
    js('localStorage.clear()')
    old.goto(url)
    snapshot = """()=>[state,events(),state.records.map(r=>{
        const a=bank.get(r.key);return [a.prompt(a.params),a.before?.[3]?.()||''];
    }),main.querySelector('.problem').innerHTML,main.querySelector('fieldset math').outerHTML]"""
    old.evaluate("""()=>{
        state=fresh();
        const names=['expand','roots','reduce','fractions','simplify','repair'];
        for(const name of names){
          const f=families.find(f=>f.id==='laws.'+name);
          for(const n of [0,1,2,3,4,5,39,10000]){
            const a=n<3?instance(f,n):reserveInstance(f,n);
            bank.set(a.key,a);
            state.records.push({key:a.key,stage:2,answers:a.inputs.map(i=>String(i.expected)),
               help:n===5?2:0,open:false,error:n===4,checked:true,order:state.records.length+1,
               ...(n<3?{}:{source:a.source})});
          }
        }
        const draft=state.records.pop();
        Object.assign(draft,{order:0,checked:false,error:true,help:2,open:true});
        draft.answers[4]='3/';
        state.records.push(draft);
        state.workshop.errors={index:3,answers:['2','quotient','div','÷','2','1'],checked:true};
        go('workshop/errors');
    }""")
    before = old.evaluate(snapshot)
    before[0].update(version=9, prep=migrated_prep(before[0]), world=js('newWorld()'), perspective=js('newPerspective()'), paths=js('newPaths()'))
    old.close()
    page.reload()
    assert js(snapshot) == before
    assert js("""()=>{
       const copy=structuredClone(state);
       validate(copy);
       copy.records.at(-1).source[1]--;
       try{validate(copy);return false}catch{return true}
    }""")
    click('moreLab')
    assert js('state.workshop.errors.index===labStart')
    start('3.4', 'repair')
    assert js('current()') == before[0]['records'][-1]
    page.reload()
    assert js('current()') == before[0]['records'][-1]
    fill(shown())
    submit()
    assert js('current().order&&!events().at(-1).independent')
    click('next')
    assert js("!bank.get(current().key).legacy&&!current().order&&!current().help")
    assert js('current().key') not in {r['key'] for r in before[0]['records']}
    page.reload()
    assert js("events().length===48&&bank.get(current().key).id==='laws.repair'")
    print('PASS 407f70a v4 restoration, 18 initial and 30 reserve exercises, old lab and new retry')


    for width, height in [(1280, 800), (1366, 768)]:
        page.set_viewport_size({'width': width, 'height': height})
        js("""()=>{
          state=fresh();
          for(const lang of ['es','en']){
            state.lang=lang;
            for(const a of bank.values())if(a.build&&a.skill[0]==='3'&&!a.source){
              for(const stage of [0,1,2]){
                const view=work({key:a.key,stage,help:3,open:true,answers:a.inputs.map(()=>'')});
                if(/undefined|NaN|Infinity/.test(view))throw Error(a.key);
                if(stage!==0)continue;
                main.innerHTML=view;
                if(document.documentElement.scrollWidth>innerWidth)throw Error(a.key);
                if(!main.querySelector('fieldset.stack'))throw Error('template '+a.key);
                for(const m of main.querySelectorAll('math'))
                  if(m.getBoundingClientRect().right>m.closest('.box').getBoundingClientRect().right)
                    throw Error('overflow '+a.id+' '+m.textContent);
              }
            }
          }
        }""")
        print('PASS ES/EN laptop layout and Nova', width, height)
    assert not errors, errors
    print('PASS offline; no external requests or page errors')
    context.close()

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    print(browser.version)
    run(browser)
    browser.close()
