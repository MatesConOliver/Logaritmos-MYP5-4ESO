"""Run from the root with python3 tests/i2b.py [--screens DIR] [--webkit]."""
import argparse
from collections import Counter
from decimal import Decimal, ROUND_FLOOR, getcontext
from fractions import Fraction
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright

getcontext().prec = 50
parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
parser.add_argument('--webkit', action='store_true')
args = parser.parse_args()
html = Path(__file__).resolve().parents[1] / 'logaritmosMYP5.html'
url = 'https://offline.test/logaritmosMYP5.html'


def as_decimal(raw):
    f = Fraction(raw)
    return Decimal(f.numerator) / f.denominator


def value(node):
    if node.tag == 'mn':
        return Decimal(node.text.replace(',', '.'))
    if node.tag == 'mi' and node.text == 'e':
        return Decimal(1).exp()
    if node.tag == 'mrow':
        return value(node[1] if node[0].tag == 'mo' else node[0])
    if node.tag == 'mfrac':
        return value(node[0]) / value(node[1])
    if node.tag == 'msup':
        return value(node[0]) ** value(node[1])
    if node.tag == 'msqrt':
        return value(node[0]).sqrt()
    assert node.tag == 'mroot', node.tag
    return value(node[0]) ** (1 / value(node[1]))


def oracle(item):
    skill, variant, params, markup = item
    expr = ET.fromstring(markup)
    if skill == '2.1':
        b, a = map(Fraction, params[:2])
        solutions = {Fraction(m, n) for m in range(-16, 17) for n in range(1, 5)
                     if b**m == a**n}
        assert len(solutions) == 1
        assert value(expr[2] if expr[0].tag == 'mi' else expr[1]) == as_decimal(a)
        return [str(solutions.pop()), 'direct']
    if skill == '2.2':
        base, m, n = map(Fraction, params)
        assert base > 1 and m and n
        for node, exponent in [(expr[0][1], m), (expr[1], n)]:
            assert abs(value(node).ln() / as_decimal(base).ln() - as_decimal(exponent)) < Decimal('1e-38')
        return [str(m), str(n), str(n / m)]
    if skill == '2.3':
        base = '10' if expr[0].text == 'log' else 'e'
        log_value = value(expr[2]).ln()
        if base == '10':
            log_value /= Decimal(10).ln()
        exponent = Fraction(log_value).limit_denominator(10000)
        assert abs(as_decimal(exponent) - log_value) < Decimal('1e-38')
        return [base, str(exponent)]
    if variant == 'chainedBase':
        b, c = value(expr[0][1]), value(expr[1])
        assert c == value(expr[3][1])
        product = c.ln() / b.ln() * value(expr[4]).ln() / c.ln()
        assert abs(product - round(product)) < Decimal('1e-38')
        return [str(b), str(round(product))]
    b, a, digits = params
    base, argument = as_decimal(b), as_decimal(a)
    x = argument.ln() / base.ln()
    lo = int(x.to_integral_value(rounding=ROUND_FLOOR))
    assert min(base**lo, base**(lo+1)) < argument < max(base**lo, base**(lo+1))
    result = [str(lo), str(lo+1)]
    if variant != 'bounds':
        result.extend([str(a), str(b)])
        if variant == 'ln':
            result.append('equal')
        rounded = round(x, digits)
        result.append(str(rounded))
        if variant == 'check':
            result.append(str(round(base**rounded, 2)))
    return result


def run(browser):
    context = browser.new_context(offline=True, viewport={'width': 1366, 'height': 768})
    page = context.new_page()
    page.set_default_timeout(4000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    context.on('request', lambda req: errors.append(req.url) if req.url != url else None)
    context.route(url, lambda route: route.fulfill(path=html, content_type='text/html; charset=utf-8'))
    page.goto(url)
    js, loc = page.evaluate, page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        assert js('document.documentElement.scrollWidth <= innerWidth'), name
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=args.screens / (name + '.png'), full_page=True)

    def start(skill, variant, stage=2):
        js("id=>go('skill/'+id)", skill)
        loc('#variant').select_option(skill + '.' + variant)
        click(f'begin/{skill}/{stage}')

    def fill(index, text):
        loc(f'[data-field="{index}"]').fill(text)

    def submit():
        loc('button[type=submit]').click()

    items = js("""()=>{
        window.describeItem=a=>[a.skill,a.variants[0].split('.')[2],a.params,a.prompt(a.params)];
        return Object.fromEntries([...bank.values()].filter(a=>a.skill[0]==='2')
          .map(a=>[a.key,describeItem(a)]));
    }""")
    counts = Counter(item[1] for item in items.values())
    assert len(counts) == 20 and min(counts.values()) >= 4
    reserves = js("""()=>{
        const rows=families.filter(f=>f.skill[0]==='2').flatMap(f=>
          [3,4,5].map(n=>reserveInstance(f,n)));
        return rows.map(a=>[a.key,describeItem(a)]);
    }""")
    assert len(reserves)==60
    assert len({key for key, _ in reserves} | items.keys()) == len(items)+len(reserves)
    reserve_answers = {key: oracle(item) for key,item in reserves}
    js("""answers=>{
        for(const f of families.filter(f=>f.skill[0]==='2')){
          for(const n of [3,4,5]){
            const a=reserveInstance(f,n);
            if(!correct(assess(a,answers[a.key])))throw Error(a.key);
          }
        }
    }""", reserve_answers)
    print('PASS 60 distinct reserve activities across all core and extra variants')
    answers = {k: oracle(v) for k, v in items.items()}
    proofs = js("""()=>available('2.1').map(a=>[a.key,a.inputs[1].options.map(([k,label])=>[k,label()])])""")
    for key, options in proofs:
        exponent = as_decimal(answers[key][0])
        for option, markup in options:
            proof=ET.fromstring(markup)
            actual=value(proof[0][0])**exponent
            assert (abs(actual-value(proof[2]))<Decimal('1e-38')) == (option=='direct'), key
    js("""answers=>{
      for(const [key,values] of Object.entries(answers)){
        const a=bank.get(key);
        if(!correct(assess(a,values)))throw Error(key+': '+assess(a,values));
        a.inputs.forEach((f,i)=>{
          const wrong=f.type==='choice'?f.options.find(([k])=>k!==values[i])[0]:'-999';
          if(checkField(f,wrong)==='ok')throw Error(key+' field '+i);
        });
        for(const lang of ['es','en']){
          state.lang=lang;
          for(const stage of [0,1,2]){
            const view=work({key,stage,help:3,open:true,answers:values,calc:['',''],step:a.steps?.length});
            if(/undefined|NaN|Infinity/.test(view))throw Error(key);
          }
        }
      }
      state=fresh();go('home');
    }""", answers)
    print('PASS independent mathematical oracle, incorrect fields, ES/EN and three stages', len(items), counts)
    assert js("""()=>{
      const check=(v,i,input,code,n=0)=>{
        const a=available('2.'+(v==='ten'?3:['log','bounds'].includes(v)?4:1))
          .filter(a=>a.variants[0].endsWith('.'+v))[n];
        return checkField(a.inputs[i],input)===code;
      };
      return check('positive',0,'4','E01',1)&&check('positive',1,'reverse','E02')&&
        check('decimal',0,'2','E03')&&check('one',0,'1','E04')&&check('fraction',0,'2','E05')&&
        pairResult('1','1',[])==='E06'&&check('negative',0,'2','E07')&&check('ten',0,'e','E08')&&
        check('log',2,'3','E09')&&check('log',4,'3.35','E10')&&check('log',4,'3,358','ok')&&
        check('log',4,'3.357','E10')&&check('fraction',0,'4/8','ok')&&check('fraction',0,'1/0','invalid')&&
        check('fraction',0,'0.333333333','retry',2)&&check('fraction',0,'2/6','ok',2);
    }""")
    print('PASS E01–E10, exact equivalence and decimal precision')
    start('2.1', 'decimal', 1)
    fill(0, '2')
    loc('[value=direct]').check()
    submit()
    assert js('current().error && !current().order')
    click('help')
    shot('calculo')
    start('2.2', 'reciprocal', 0)
    fill(0, '2')
    fill(1, '−3')
    fill(2, '−6/4')
    submit()
    assert js('events()[0].independent')
    shot('base-comun')
    start('2.2', 'combinedRoots')
    click('help')
    click('help')
    click('help')
    shot('extra')
    old = js('current().key')
    click('next')
    assert js("key=>current().key!==key&&bank.get(current().key).tags==='X'", old)
    for i, answer in enumerate(['-1', '2/3', '-2/3']):
        fill(i, answer)
    submit()
    assert js("events().at(-1).extra && progress(skills['2.2'],true).independent===1 && progress(skills['2.2']).independent===1")
    start('2.4', 'check')
    assert not loc('#calcA').count()
    fill(0, '-4')
    fill(1, '-3')
    submit()
    assert js('current().step===1') and not loc('#calcA').count()
    fill(2, '1/2')
    fill(3, '10')
    submit()
    assert js('current().error && current().step===1')
    fill(2, '10')
    fill(3, '0,5')
    submit()
    click('language')
    page.reload()
    assert js("current().step===2 && current().error && state.lang==='en'")
    loc('#calcA').fill('10')
    loc('#calcB').fill('1/2')
    page.reload()
    assert loc('#calcB').input_value() == '1/2'
    click('calc/3')
    assert loc('#calculation').inner_text().startswith('-3.3219')
    click('calc/4')
    assert loc('#calculation').inner_text().startswith('-3.3219')
    loc('#calcB').fill('1')
    click('calc/4')
    assert 'domain' in loc('#calculation').inner_text()
    fill(4, '-3.322')
    loc('#calcA').fill('1/2')
    loc('#calcB').fill('-3.322')
    click('calc/2')
    assert abs(float(loc('#calculation').inner_text())-10)<0.005
    fill(5, '10')
    shot('precision')
    submit()
    assert js('current().order&&!events().at(-1).independent')
    click('language')
    print('PASS staged calculator, error history, analogous extra, reload and language')
    page.set_viewport_size({'width':1280,'height':800})
    start('2.3', 'eRoot', 0)
    loc('[value=e]').check()
    fill(1, '1/2')
    shot('neperiano')
    js("go('explore/2.1')")
    first, second, why = [loc(f'[data-explore="{k}"]') for k in ['first','second','why']]
    first.fill('7/13')
    second.fill('169/49')
    why.select_option('inverse')
    click('predict/2.1')
    click('experiment/2.1')
    first.fill('14/26')
    second.fill('338/98')
    why.select_option('inverse')
    click('predict/2.1')
    assert 'ya aparece' in loc('[role=status]').inner_text()
    first.fill('1,25')
    second.fill('0.64')
    click('predict/2.1')
    page.reload()
    assert loc('.good').count()
    shot('creacion')
    js("go('explore/2.3')")
    loc('#science').select_option('2')
    first.fill('0,001')
    second.fill('−3')
    why.select_option('up')
    click('predict/2.3')
    assert loc('.good').count()
    shot('notacion')
    loc('#science').select_option('6')
    assert first.input_value()=='' and not loc('.good').count()
    js("go('explore/2.4')")
    for method,reason in [('direct','power'),('common','shared'),('change','between'),('none','domain')]:
        first.select_option(method)
        why.select_option(reason)
        click('predict/2.4')
        assert loc('.good').count()
        if method=='change':
            shot('estrategia')
        click('experiment/2.4')
    assert js('events().length===3')
    print('PASS free explorations, distinct rational pairs, no credit')
    data = js("state")
    click('save')
    with page.expect_download() as downloaded:
        click('export')
    path = downloaded.value.path()
    js("()=>{state=fresh();go('save')}")
    loc('#file').set_input_files(path)
    click('confirm')
    page.reload()
    assert js('state') == dict(data, route='save')
    assert js("""()=>{
        const copy=structuredClone(state);
        copy.explore['2.1'].history.push(['1','1']);
        try{validate(copy);return false}catch{}
        const old={version:2,labs:newLabs(),lang:'es',large:false,route:'home',
          records:[{key:'exponent:9/1:3/1:',stage:2,answers:['1/2','direct'],help:0,
          error:false,open:false,checked:true,order:1}]};
        state=validate(old);
        return progress(skills['2.1']).covered.has('2.1.fraction');
    }""")
    print('PASS export, import, invalid pair rejection, migration of I1 root evidence from v2')

    for skill in ['2.1','2.2','2.3','2.4']:
        js("""id=>{
          state=fresh();
          for(const a of available(id).filter(a=>!a.source)){
            state.records.push({key:a.key,stage:2,answers:a.inputs.map(()=>''),help:3,open:false,
              error:false,checked:false,order:0,...(a.steps?{step:0,calc:['','']}:{})});
          }
          go('skill/'+id);
        }""", skill)
        required = js('id=>skills[id].required',skill)
        for i in range(len(required)+1):
            click('begin/'+skill+'/2')
            if i==0:
                click('help')
                page.reload()
                assert js('current().help===1')
            item = js("""()=>{
              const a=bank.get(current().key);
              if(!a.source||a.tags==='X')throw Error(a.key);
              return [a.skill,a.variants[0].split('.')[2],a.params,a.prompt(a.params)];
            }""")
            values=oracle(item)
            # Exercise each visible field and the normal form handler, including locked steps.
            js("""values=>{
              while(!current().order){
                const step=current().step;
                for(const input of main.querySelectorAll('[data-field]:enabled')){
                  const v=values[+input.dataset.field];
                  if(input.type==='radio'){
                    if(input.value!==v)continue;
                    input.checked=true;
                  }else input.value=v;
                  input.dispatchEvent(new Event('input',{bubbles:true}));
                }
                main.querySelector('form').requestSubmit();
                if(!current().order&&current().step===step)throw Error(current().key+' '+main.innerText);
              }
            }""",values)
            expected=1 if i+1<len(required) else 2 if i+1==len(required) else 3
            assert js("id=>progress(skills[id]).level", skill)==expected
            click('skill/'+skill)
        page.reload()
        assert js("id=>progress(skills[id]).level===3&&progress(skills[id],true).independent===0",skill)
        assert js("""()=>{
          const copy=structuredClone(state);
          copy.records.at(-1).source[1]+=7;
          try{validate(copy);return false}catch{return true}
        }""")
        print('PASS exhaustion, recovery, coverage, consolidation and tamper rejection',skill)
    assert not errors, errors
    print('PASS offline, no page errors or external requests')
    context.close()


with sync_playwright() as pw:
    if args.webkit:
        browser=pw.webkit.launch()
    else:
        browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    print(browser.version)
    run(browser)
    browser.close()
