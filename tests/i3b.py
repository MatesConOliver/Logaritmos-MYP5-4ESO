"""Chromium offline. Run python3 tests/i3b.py [--screens validacion/I3b]."""
import argparse
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import json
import math
from math import isqrt
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

from playwright.sync_api import sync_playwright
from migration_expectations import migrated_prep

root = Path(__file__).resolve().parents[1]
url = 'https://offline.test/logaritmosMYP5.html'
html = (root / 'logaritmosMYP5.html').read_text()
base = '9e153910e8fa7077ece1be2b4e1f53c97fa6634a'
parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
args = parser.parse_args()


# Only the displayed MathML and task instructions enter the oracle.
def number(e):
    if e.tag == 'mrow':
        return number(next(n for n in e if n.tag != 'mo'))
    if e.tag == 'mfrac':
        return number(e[0]) / number(e[1])
    if e.tag == 'mi':
        return e.text
    return F(e.text.replace(',', '.'))


def power_index(b, value):
    return next(i for i in range(-16, 17) if b**i == value)


def dec(v):
    return D(v.numerator) / v.denominator


def unknown(m):
    b, a, e = number(m[0][1]), number(m[1]), number(m[-1])
    if b == 'x':
        x = next(q for i in range(2, 40) for q in (F(i), F(1, i)) if q**int(e) == a)
        return ['base', 'base', 'right'] + ([-x, x, 'base'] if e % 2 == 0 else [x])
    if a == 'x':
        x = next(q for i in range(1, 40) for q in [F(i), F(1, i)]
                 if q**e.denominator == b**e.numerator) if e.denominator > 1 else b**int(e)
        return ['arg', 'arg', 'right', x]
    x = next(F(i, j) for j in [1, 2, 3] for i in range(-10, 11) if b**i == a**j)
    return ['exp', 'exp', 'right', x]


def exponential(m, text, method):
    power = m.find('msup')
    factor = F(1) if m[0] == power else number(m[0])
    b, rhs = number(power[0]), number(m[-1])
    a = rhs / factor
    exponent = power[1]
    k = number(exponent[0]) if exponent[0].tag == 'mn' else F(1)
    shift = (1 if exponent[-2].text == '+' else -1)*number(exponent[-1]) if len(exponent) > 2 else 0
    inputs = [a, k] if b == 'e' else [b, a] if method == 'def' else [a, b]
    rounding = re.search(r'(\d+) decimales', text)
    if not rounding:
        common = F(re.search(r'Potencias de (\d+)', text)[1])
        u, v = power_index(common, b), power_index(common, a)
        return [method, *([u, v] if method == 'common' else inputs), F(v, u)]
    answer = [method, *inputs]
    if factor != 1:
        assert a > 0 and a != 1
        answer.append('above' if a > 1 else 'below')
    if shift:
        answer.extend([-shift, k])
    with localcontext() as ctx:
        ctx.prec = 48
        log_base = D(1) if b == 'e' else dec(b).ln()
        sol = (dec(a).ln()/log_base-dec(F(shift)))/dec(k)
        rounded = round(sol, int(rounding[1]))
        left = dec(factor)*((dec(k)*rounded+dec(F(shift)))*log_base).exp()
        assert abs(left-dec(rhs)) > D('1e-10'), (text, left)
    return [*answer, rounded, 'less' if left < dec(rhs) else 'more']


def linear(expr):
    groups = re.fullmatch(r'(-?\d*)x([+-]\d+)?', expr)
    return F({'': '1', '-': '-1'}.get(groups[1], groups[1])), F(groups[2] or 0)


def logs(m):
    base_node = m.find('msub')
    b = F(10) if base_node is None else number(base_node[1])
    line = ''.join('log' if e.tag == 'msub' else ''.join(e.itertext()) for e in m).replace('−', '-')
    args = re.findall(r'log\(([^)]+)\)', line)
    k, h = linear(args[0])
    bounds = [-h/k]
    if '=log' in line:
        c, d = linear(args[1])
        bounds.append(-d/c)
        x = (d-h)/(k-c)
        rule = 'equal'
    else:
        target = b**int(number(m[-1]))
        if len(args) == 1:
            rule, x = 'power', (target-h)/k
        elif 'x' not in args[1]:
            rule = 'divide' if '-log' in line else 'product'
            a = target*F(args[1]) if rule == 'divide' else target/F(args[1])
            x = (a-h)/k
        else:
            c, d = linear(args[1])
            bounds.append(-d/c)
            A, B, C = k*c, k*d+c*h, h*d-target
            disc = B*B-4*A*C
            delta = isqrt(int(disc))
            assert delta**2 == disc
            candidates = sorted([(-B+sign*delta)/(2*A) for sign in (-1, 1)])
            x, = [v for v in candidates if k*v+h > 0 and c*v+d > 0]
            bad, = [v for v in candidates if v != x]
            return ['gt' if k > 0 else 'lt', max(bounds) if k > 0 else min(bounds),
                    'product', *candidates, x, k*bad+h]
    assert k*x+h > 0
    return ['gt' if k > 0 else 'lt', max(bounds) if k > 0 else min(bounds), rule, k*x+h, x]


def paths(m):
    return number(m[0][1]), number(m[3][1]), int(number(m[-1]))


def solve(item, method='ln'):
    kind, markup, extra, text = item
    m = ET.fromstring(markup)
    if m.find('msup') is not None:
        result = exponential(m, text, method)
    elif kind in ('single', 'equal', 'combined', 'invalid'):
        result = logs(m)
    elif len(m) == 4:
        result = unknown(m)
    else:
        b, c, g = paths(m)
        if kind == 'general':
            h, j, total = paths(ET.fromstring(extra[0]))
            assert (b == c) == (h == j) and h != b and g != total
            z = power_index(h, number(ET.fromstring(extra[1])[-1]))
            result = ['product' if b == c else 'split', b**g if b == c else g, total-z, j**(total-z)]
        elif kind == 'parametric':
            p = int(re.search(r'p = (-?\d+)', text)[1])
            first = p if 'C' not in extra[0] else g-p
            result = [b, c, g, b**first, c**(g-first)]
        else:
            result = [v for i in ([-2] if kind == 'pair' else [-2, 1, 2])
                      for v in (b**i, c**(g-i))]
    return list(map(str, result))


published = '80f0a4b2e8e50c7b005944ea1e0ead275474bf30'


def published_profile(context):
    """Reproduce R1–R4 in the published file. Build a genuine v5 save in its own runtime."""
    old = context.new_page()
    prior = subprocess.check_output(['git','show',published+':logaritmosMYP5.html'],cwd=root)
    old.route(url, lambda route: route.fulfill(body=prior,content_type='text/html'))
    old.goto(url)
    baseline = old.evaluate("""()=>{
      const rows=kind=>{
        const f=families.find(f=>f.id==='solve.'+kind);
        return sequence(f.limit+4,i=>i<6?instance(f,i):reserveInstance(f,i-3));
      };
      const same=rows('same'),different=rows('different'),pairs=rows('pair');
      const copies=pairs.filter(p=>same.concat(different).some(a=>a.prompt()===p.prompt()&&
        correct(assess(p,['1/'+a.content[0],String(nth(a.content[1],a.content[2]+1))]))));
      const rejected=pool=>pool.filter(({content:[b,c,g]})=>{
        if(b===c)return false;
        const y=(c**(g-Math.log(3)/Math.log(b))).toPrecision(13);
        return pathCheck([b,c,g],'3',y)==='E19'&&Math.abs(estimate(b,3)+estimate(c,y)-g)<1e-10;
      }).map(a=>a.content);
      const copiedCalculation=(kind,values)=>{
        const a=rows(kind)[0];start(a,2);
        current().answers.splice(0,values.length,...values);
        document.querySelector('form').requestSubmit();
        if(current().step!==1)throw Error('setup');
        current().calc=values.slice(1,3);render();calculate(5);
        return document.querySelector('#calculation').textContent;
      };
      return {copies:copies.length,rejected:[rejected(different),rejected(pairs)],
        approx:pathCheck([2,4,1],'3','0.4444444444444'),noise:assess(pairs[1],['1.0000000000001','9']),
        def:copiedCalculation('approx',['def','5','30']),natural:copiedCalculation('natural',['ln','25/6','3/10','above']),
        messages:[2,5].map(i=>solveErrorCase(i).hints()[2])};
    }""")
    assert baseline['copies'] == 176
    assert list(map(len,baseline['rejected'])) == [20,12]
    assert baseline['approx'] == 'E19' and baseline['noise'] == ['ok','ok']
    assert baseline['def'].startswith('0,473197') and baseline['natural'].startswith('-3,951131')
    assert all('no satisface' in msg for msg in baseline['messages'])
    print('PASS 80f0a4b reproduction, 176 overlaps, 20 + 12 rejected decimals, noise, two calculators and E19')

    # Include every retired ID, both starter and reserve, and keep drafts with
    # specific hints, an earlier accepted near-integer, plus the old E19 case.
    profile = old.evaluate("""()=>{
      state=fresh();
      const family4=k=>families.find(f=>f.id==='solve.'+k);
      function add(k,i,values,flags={}){
        const f=family4(k),a=i<6?instance(f,i):reserveInstance(f,i-3);
        bank.set(a.key,a);
        const row={key:a.key,stage:2,answers:values||a.inputs.map(()=>''),help:0,
          open:false,error:false,checked:false,order:0,...flags,...(a.source?{source:a.source}:{})};
        state.records.push(row);
        return [a,row];
      }
      add('same',0,['1','4','2','2','4','1'],{checked:true,order:1});
      add('different',0,['1','9','2','3','4','1'],{checked:true,order:2});
      add('different',7,['3','0.4444444444444','1','4','2','1'],{checked:true,error:true});
      add('natural',0,['ln','25/6','0,3','above','4,',''],{step:1,calc:['25/6','e']});
      for(const k of ['pair','general'])for(let i=0;i<176;i++){
        const [a,r]=add(k,i);
        if(k==='pair'&&i===1)Object.assign(r,{answers:['1.0000000000001','9'],order:3,checked:true});
        if(k==='general'&&i===0)Object.assign(r,{answers:['product','4','2','169'],order:4,checked:true});
        if(k==='pair'&&i===6)Object.assign(r,{answers:['1/5','625'],order:5,checked:true});
        if(i===5||i===175)Object.assign(r,{help:2,open:true,error:true});
        if(i===175)r.answers[1]='7/';
      }
      state.paths.same.rows=[['5','12/5']];state.paths.same.tried=true;
      state.paths.different.draft=['2/','100','1'];
      state.lang='en';state.large=true;
      go('work/'+state.records.at(-1).key);
      validate(structuredClone(state));
      return [state,events(),state.records.map(r=>bank.get(r.key).prompt())];
    }""")
    old.close()
    return profile,baseline['rejected']


def check_published(page,profile,rejected):
    js = page.evaluate
    assert js('state.version') == 9
    saved,events,prompts = profile
    saved.update(version=9, prep=migrated_prep(saved), world=js('newWorld()'), perspective=js('newPerspective()'))
    # An obsolete E19 must not turn into a completion or invalidate the save.
    saved['records'][2]['checked'] = False
    assert js('state') == saved
    assert js('events()') == events
    assert js("progress(skills['4.4']).level===3&&current().answers[1]==='7/'")
    assert js('state.records.map(r=>bank.get(r.key).prompt())') == prompts
    assert js("""()=>{
        const pair=state.records.find(r=>r.key.startsWith('solve.pair'));
        const task=bank.get(pair.key);
        if(!task.legacy||choose('4.4',2,null,'4.4.pair').legacy)return false;
        const copy=reviewResults(task,{...pair,answers:['2/4','8']});
        const fresh=reviewResults(task,{...pair,answers:['1/4','16']});
        const tampered=structuredClone(state);
        tampered.records.at(-1).source[1]--;
        try{validate(tampered);return false}catch{}
        return copy[0]==='sharedPair'&&!validAttempt(copy)&&correct(fresh);
    }""")
    assert js("""rows=>rows.every(([b,c,g])=>{
      const y=(c**(g-Math.log(3)/Math.log(b))).toPrecision(13);
      return pathCheck([b,c,g],'3',y)==='ok';
    })""",rejected[0]+rejected[1])
    page.reload()
    assert js('state') == saved
    assert js('events()') == events
    print('PASS all 352 retired IDs, restored work, credits and drafts, rejected index and 32 corrected cases')
    js("localStorage.clear()")
    page.reload()



def run(browser):
    context = browser.new_context(offline=True, viewport={'width': 1280, 'height': 800})
    errors = []
    context.on('request', lambda req: errors.append(req.url) if req.url != url else None)
    context.route('**/*', lambda r: r.fulfill(body=html, content_type='text/html')
                  if r.request.url == url else r.abort())
    profile,rejected = published_profile(context)
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(e.stack))
    page.set_default_timeout(4000)
    page.goto(url)
    js, loc = page.evaluate, page.locator
    check_published(page,profile,rejected)
    assert not errors, errors
    rows = js("""()=>{
      const rows=[];
      for(const f of families.filter(f=>f.skill[0]==='4')){
        for(let i=0;i<f.limit+4;i++){
          const a=i<6?instance(f,i):reserveInstance(f,i-3);
          if(i<6&&!bank.has(a.key))throw Error(a.key);
          bank.set(a.key,a);
          const box=document.createElement('form');
          box.innerHTML='<div class="problem">'+a.prompt()+'</div><small>'+a.instruction()+'</small>'+
            structuredFields(a,{answers:a.inputs.map(()=>'')},a.inputs.map(()=>'ok'));
          const problem=box.querySelector('math').outerHTML;
          const lesson=document.createElement('div');
          lesson.innerHTML=a.theory()+a.hints()[0];
          if([...lesson.querySelectorAll('math')].some(m=>m.outerHTML===problem))throw Error('example '+a.key);
          if(/undefined|NaN|Infinity|&lt;m[irosn]/.test(box.innerHTML+lesson.innerHTML))throw Error(a.key);
          rows.push([a.key,i,a.tags,[f.id.slice(6),problem,[...box.querySelectorAll('math')].slice(1).map(m=>m.outerHTML),box.textContent]]);
        }
      }
      return rows
    }""")
    keys = [row[0] for row in rows]
    assert len(set(keys)) == len(keys)
    assert sum(i < 6 for _, i, *_ in rows) == 120
    assert len(Counter(item[0] for *_, item in rows)) == 20
    answers, alternatives, by_kind = {}, {}, {}
    for key, i, tags, item in rows:
        kind = item[0]
        assert (tags == 'X') == (kind in ['single','equal','combined','invalid','algebraicExponent','parametric'])
        by_kind.setdefault(kind, []).append(key)
        try:
            answers[key] = solve(item)
            if answers[key][0] == 'ln':
                alternatives[key] = [solve(item, m) for m in ['def','log']+(['common'] if kind == 'exact' else [])]
        except Exception:
            print(key, item)
            raise
    js("""([answers,ways])=>{
      for(const [key,values] of Object.entries(answers)){
        const a=bank.get(key);
        for(const row of [values,...ways[key]||[]]){
          const codes=assess(a,row);
          if(!correct(codes))throw Error([key,row,codes].join(' · '));
        }
        for(const [i,f] of a.inputs.entries()){
          const u=values.slice();
          if(f.options){
            if(i===0&&a.labels)continue;
            u[i]=f.options.find(([id])=>id!==u[i])[0];
          }else u[i]='-999999';
          if(correct(assess(a,u)))throw Error(key+' field '+i);
        }
      }
    }""", [answers, alternatives])
    for kind, group in by_kind.items():
        assert len(group) > 50
        assert len({tuple(answers[k]) for k in group[:6]}) >= 4, kind
    assert any(F(answers[k][-2]) < 0 for k in by_kind['invalid'])
    assert {answers[k][0] for k in by_kind['invalid']} == {'gt','lt'}
    print('PASS 120 starters and', len(rows)-120, 'reserves, DOM oracle, alternate methods and wrong fields')

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        assert not errors, errors
        assert js("document.documentElement.scrollWidth<=innerWidth")
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=args.screens / (name+'.png'), full_page=True)

    def start(kind, stage=2, index=0):
        js("([key,stage])=>start(bank.get(key),stage)", [by_kind[kind][index], stage])

    def fill(row, offset=0):
        for i, value in enumerate(row, offset):
            field = loc(f'[data-field="{i}"]')
            if field.evaluate("e=>e.tagName==='SELECT'"):
                field.select_option(value)
            else:
                field.fill(value)

    def submit():
        loc('button[type=submit]').click()

    def solution():
        return answers[js('current().key')].copy()

    def assert_code(kind, i, value, code, index=0):
        key = by_kind[kind][index]
        row = answers[key].copy()
        row[i] = value
        result = js('([k,row])=>assess(bank.get(k),row)', [key, row])
        assert result[i] == code, (kind, row, result)

    assert_code('arg', -1, '-8', 'E03')
    assert_code('frac', -1, '81', 'E05')
    assert_code('exp', -1, '1', 'E04', 1)
    assert_code('exp', -1, '4', 'E07', 3)
    assert_code('base', 4, '-4', 'E18')
    assert_code('base', 1, 'exp', 'E06')
    assert_code('base', 2, 'swap', 'E02')
    assert_code('factor', 1, '28', 'E17')
    assert_code('natural', 2, '1', 'coefficient')
    assert_code('approx', 1, '5', 'E09')
    assert_code('approx', -2, '2.10', 'E10')
    assert_code('general', 0, 'product', 'E14', 1)
    assert_code('invalid', -2, '-8', 'E18')
    assert_code('combined', -2, '1', 'E13', 1)
    assert js("""()=>{
        const check=(...args)=>pathCheck(...args);
        return ['0.5','2/4','0,5'].every(x=>check([2,2,2],x,'8',[['1/2','8']])==='repeated')
          &&check([2,2,2],'8','0.5',[['1/2','8']])==='ok'
          &&check([2,2,2],'0.5','8.000000000000001')==='E19'
          &&check([2,8,2],'1/2','512')==='ok'
          &&check([2,3,2],'1/2','27.00000001')==='E19'
          &&check([2,3,2],'1/2','27.00000000001',[['0,5','27']])==='repeated'
          &&check([2,3,2],'1.414213562373095','5.19615242270663')==='ok'
          &&check([2,3,2],'0','1')==='E18'&&check([2,3,2],'1/0','9')==='invalid'
    }""")
    print('PASS diagnostics, exact pairs, repeated vs incorrect, irrational and small coordinates')
    # R3. Compare every validated calculator route with the Decimal oracle.
    js("""([answers,ways])=>{
      for(const [key,alternatives] of Object.entries(ways)){
        const a=bank.get(key);
        if(!a.sub)continue;
        for(const row of [answers[key],...alternatives]){
          const value=a.solveCalc(row),rounded=Number(value.toFixed(row.at(-2).split('.')[1].length));
          if(rounded!==Number(row.at(-2)))throw Error(key+' '+row);
        }
      }
    }""",[answers,alternatives])
    # Simulate full depletion, including the last reserve of each family.
    js("""()=>{
      for(const f of families.filter(f=>f.skill[0]==='4')){
        const v=f.variants[0],last=reserveInstance(f,f.limit);
        state.records=available(f.skill).filter(a=>a.id===f.id).map(a=>({key:a.key}));
        if(reserve(v))throw Error('repeated '+v);
        state.records=state.records.filter(r=>r.key!==last.key);
        if(reserve(v)?.key!==last.key)throw Error('last '+v);
      }
    }""")
    print('PASS full depletion and recovery of last reserve for all 20 variants')
    # R1. Equality of prompts alone would miss a point common to two curves.
    # Inspect the actual complete solutions, including the independent transfer.
    collections = {k:set() for k in ('same','different','pair','general')}
    shown = js("""()=>available('4.4').map(a=>{
        const el=document.createElement('div');
        el.innerHTML=a.hints()[2];
        return [a.key,el.textContent];
    })""")
    worked = dict(shown)
    points = [(None,F(2),F(11,2)), (None,F(2),F(23,2)), (None,F(4),F(23,4)),
              (None,F(4),F(29,4)), (None,F(5),F(29,5))]
    for key, _, _, (kind, markup, extra, _) in rows:
        if key not in worked:
            continue
        if kind in collections:
            collections[kind].add(paths(ET.fromstring(markup)))
        if kind == 'general':
            points.append((key,number(ET.fromstring(extra[1])[-1]),F(answers[key][-1])))
        else:
            tuples = re.findall(r'\(([\d/]+), ([\d/]+)\)', worked[key])
            assert len(tuples) == (3 if kind in ('same','different') else 1), worked[key]
            points.extend((key,F(x),F(y)) for x,y in tuples)
    assert [len(v) for v in collections.values()] == [88,140,176,176]
    assert len(set.union(*collections.values())) == 580
    for key, _, _, (kind, markup, _, _) in rows:
        if kind != 'pair':
            continue
        b,c,g = paths(ET.fromstring(markup))
        for owner,x,y in points:
            if owner != key and (x.denominator>1 or y.denominator>1):
                assert abs(math.log(x,b)+math.log(y,c)-g)>1e-10,(key,owner,x,y)
    js("()=>{state=fresh();go('skill/4.4')}")
    click('begin/4.4/2')
    for index,kind in enumerate(['same','different','pair','general']):
        assert js('current().key') == by_kind[kind][0]
        if kind=='pair':
            assert not js("correct(assess(bank.get(current().key),['1/2','8']))")
        fill(solution())
        submit()
        assert js("events().at(-1).independent")
        shot('R1-'+str(index+1)+'-'+kind)
        if index<3:
            click('next')
    assert js("progress(skills['4.4']).level===2")
    for kind in ['pair','general']:
        start(kind,index=1)
        for _ in range(3):
            click('help')
        old_key=js("current().key")
        click('next')
        assert js("current().key") != old_key
        assert js("bank.get(current().key).id") == 'solve.'+kind
        fill(solution())
        submit()
        assert js("events().at(-1).independent")
    for kind in ['pair','general']:
        js("""kind=>{
          state=fresh();
          const f=families.find(f=>f.id==='solve.'+kind);
          for(const i of f.params){start(bank.get(instance(f,i).key),2);current().help=3}
          go('skill/4.4');
        }""",kind)
        loc('#variant').select_option('4.4.'+kind)
        click('begin/4.4/2')
        assert js('current().source[1]') == 3
        for _ in range(3):
            click('help')
        page.reload()
        click('next')
        assert js('current().source[1]') == 4
        fill(solution())
        submit()
        assert js('!!current().order&&events().at(-1).independent')
    print('PASS R1 separate banks, cross-check all shown points, recommended journey and reserve retry')

    # R2. Exact points remain distinct even when the difference is very small.
    js("""()=>{
        function expect(expected,eq,x,y,history=[],one=false){
          const code=pathCheck(eq,x,y,history,one);
          if(code!==expected)throw Error([eq,x,y,code,expected]);
        }
        const same=[2,2,2],related=[2,4,1],mixed=[2,3,2];
        for(const y of ['4/9','8/18','0.4444444444444','0,4444444444444']){
          expect('ok',related,'3',y,[],true);
          expect('repeated',related,'3',y,[['3','4/9']]);
        }
        expect('repeated',related,'3','4/9',[['3','0,4444444444444']]);
        expect('E19',related,'3','0.444444444');
        expect('E19',related,'3','4444444444444/10000000000000');
        expect('ok',related,'1/2','16',[],true);
        expect('ok',mixed,'1/2','27',[],true);
        expect('ok',same,'1/2','8',[['8','0,5']],true);
        expect('pairResolution',mixed,'1.0000000000001','9',[],true);
        expect('repeated',mixed,'1.0000000000001','9',[['1','9']]);
        expect('pairResolution',related,'2','1.0000000000001',[],true);
        expect('ok',same,'10000000000001/10000000000000','40000000000000/10000000000001',[['1','4']],true);
        expect('ok',related,'10000000000001/10000000000000','400000000000000000000000000/100000000000020000000000001',[['1','4']],true);
        expect('E18',mixed,'-1','9');
        expect('E19',same,'0.5','8.0000000000001');
        expect('E19',mixed,'1.414213562373095','5.196152424');
        expect('invalid',mixed,'1/0','9');
    }""")
    # Verify a decimal solution from the displayed bases in each mixed task.
    cases=[]
    for key,i,_,(kind,markup,_,_) in rows:
        if kind not in ('different','pair'):
            continue
        b,c,g = paths(ET.fromstring(markup))
        if b == c:
            continue
        with localcontext() as ctx:
            ctx.prec=48
            exponent=D(g)-D(3).ln()/dec(b).ln()
            y=(dec(c).ln()*exponent).exp()
            cases.append([int(b),int(c),g,format(y,'.13g')])
    assert len(cases)==268
    assert js("""rows=>rows.every(([b,c,g,y])=>pathCheck([b,c,g],'3',y)==='ok')""",cases)
    # Use a real reserve and check a duplicate without losing the two other rows.
    js("""()=>{
      state=fresh();
      const f=families.find(f=>f.id==='solve.different'),a=reserveInstance(f,4);
      bank.set(a.key,a);
    }""")
    start('different',index=7)
    assert paths(ET.fromstring(loc('.problem').inner_html())) == (2,4,1)
    fill(['3','0,4444444444444','1','4','1/2','16'])
    submit()
    assert js("current().order&&!current().error&&events().at(-1).independent")
    shot('R2-aproximacion')
    page.reload()
    assert js("current().answers[1]==='0,4444444444444'&&current().order")
    js("()=>{state=fresh();go('home')}")
    start('different',index=7)
    fill(['3','4/9','3','0.4444444444444','1/2','16'])
    submit()
    assert 'otra fila' in loc('#msg2').inner_text()
    fill(['1','4'],2)
    submit()
    assert js("current().order&&current().answers.join()==='3,4/9,1,4,1/2,16'")
    # Mixed-base 11 and 2, total one, has the integer pair (1, 2).
    start('pair',index=1)
    fill(['1.0000000000001','2'])
    submit()
    assert js("current().checked&&!current().order&&!current().error")
    assert 'precisión' in loc('#msg0').inner_text()
    page.reload()
    fill(['1/11','4'])
    submit()
    assert js("current().order&&events().at(-1).independent")
    print('PASS R2 rational equivalence, approximations, resolution, duplicates, preserved rows and independent retry')

    js("()=>{state=fresh();go('home')}")
    for kind,index,method in [('approx',0,'def'),('approx',1,'ln'),('factor',0,'log'),
                              ('model',0,'def'),('natural',0,'ln'),('natural',1,'log'),
                              ('algebraicExponent',0,'ln')]:
        start(kind,index=index)
        assert not loc('[data-action="calc/5"]').count()
        key=js('current().key')
        row=next(v for v in [answers[key],*alternatives[key]] if v[0]==method)
        fill(row[:-2])
        submit()
        assert js('current().step===1')
        assert loc('label:has(#calcA)').inner_text().strip()=='U'
        assert loc('label:has(#calcB)').inner_text().strip()=='V'
        click('calc/5')
        result=loc('#calculation').inner_text().replace(',','.')
        assert round(D(result),len(row[-2].split('.')[1]))==D(row[-2])
        if kind=='approx' and index==0:
            assert result.startswith('2.113282')
            shot('R3-definicion')
        if kind=='natural' and index==0:
            assert result.startswith('4.757054')
            shot('R3-base-e')
        # Free arithmetic cannot change what the checked procedure means.
        loc('#calcA').fill('2')
        loc('#calcB').fill('3')
        click('calc/2')
        assert loc('#scratchResult').inner_text()=='8'
        click('calc/5')
        assert loc('#calculation').inner_text().replace(',','.')==result
        fill(row[-2:],len(row)-2)
        click('calc/6')
        value=D(loc('#substitution').inner_text().split('≈')[1].strip().replace(',','.'))
        rhs=dec(number(ET.fromstring(loc('.problem').inner_html())[-1]))
        assert ('less' if value<rhs else 'more')==row[-1] and value!=rhs
        submit()
        assert js("!!current().order&&events().at(-1).independent")
    print('PASS R3 verified procedure, all numerical routes, signed coefficients and substitution')
    js("()=>{state=fresh();go('home')}")

    click('space/4')
    shot('01-espacio')
    click('skill/4.3')
    assert loc('#variant option').count() == 5
    click('begin/4.3/2')
    for i, kind in enumerate(['single','equal','combined','invalid','single']):
        assert js("bank.get(current().key).id") == 'solve.'+kind
        fill(solution())
        submit()
        assert js("progress(skills['4.3']).level") == (1 if i < 3 else 2 if i == 3 else 3)
        assert js("count(core)===0&&recommendation().tags!=='X'")
        if i == 3:
            shot('06-dominio')
        if i < 4:
            click('next')
    assert js("events().every(e=>e.extra)")
    print('PASS Recommended in 4.3, extra-only autonomy and later consolidation')

    start('base', 0)
    row = solution()
    fill(row)
    submit()
    shot('02-base')
    start('factor', 1)
    row = solution()
    fill(row[:-2])
    submit()
    assert js("current().step===1")
    shot('03-guia')
    fill(row[-2:], len(row)-2)
    submit()
    assert js('!!current().order')
    start('natural', 1)
    row = solution()
    assert not loc('#calcA').count()
    fill(row[:-2])
    submit()
    assert loc('#calcA').is_visible()
    loc('#calcA').fill('25/6')
    loc('#calcB').fill('e')
    click('calc/5')
    assert loc('#calculation').inner_text().startswith('4,757')
    fill(['4,757', row[-1]], len(row)-2)
    submit()
    assert js('!current().error&&!current().order')
    page.reload()
    assert js("current().step===1&&current().calc[1]==='e'")
    fill(['1,43', row[-1]], len(row)-2)
    submit()
    assert js("current().error")
    fill(row[-2:], len(row)-2)
    submit()
    assert js('!!current().order&&!events().at(-1).independent')
    shot('04-natural')
    click('next')
    assert js("!current().error&&bank.get(current().key).id==='solve.natural'")
    page.set_viewport_size({'width': 1366, 'height': 768})
    start('approx')
    row = solution()
    fill(['log','5','30'])
    submit()
    assert not loc('#calcA').count() and js('current().error')
    fill(['def','5','30'])
    submit()
    assert loc('#calcA').count() == 1
    fill(row[-2:], 3)
    shot('05-autonomia')
    submit()
    start('exact')
    fill(alternatives[js('current().key')][-1])
    assert not loc('#calcA').count()
    submit()
    assert js('!!current().order')
    print('PASS calculator permissions, exact method, change of strategy, precision and full natural model')

    def try_pair(values):
        for i, v in enumerate(values):
            loc(f'[data-coordinate="{i}"]').fill(v)
        loc('[data-coordinate="0"]').press('Enter')

    total = js('events().length')
    js("go('workshop/plan')")
    for i, row in enumerate([
        ['isolate','above','same','ready','initial'], ['ready','above','log','ready','initial'],
        ['isolate','above','def','divide','initial'], ['ready','above','def','ready','initial'],
        ['isolate','above','log','ready','initial'], ['isolate','below','log','divide','initial']
    ]):
        fill(row)
        click('tryLab')
        page.reload()
        assert loc('.good').count() == 1
        if i == 2:
            shot('14-plan')
        click('moreLab')
    js("go('workshop/same')")
    assert loc('table').count() == 0 and not loc('[data-point]').count()
    try_pair(['0.5','22'])
    assert 'no satisface' in loc('#trial').inner_text()
    for pair in [['1','12'],['2','6'],['3','4'],['5','12/5'],['0,5','24']]:
        try_pair(pair)
    page.reload()
    assert loc('tbody tr').count() == 5
    point = loc('[data-point="4"]')
    point.focus()
    page.keyboard.press('Enter')
    assert '0,5' in loc('#point').inner_text()
    loc('[data-point="1"]').click()
    assert '2 ; 6' in loc('#point').inner_text()
    shot('07-curva')
    js("go('workshop/different')")
    assert not loc('table').count()
    for i in [0,1,2,3,-1,4]:
        try_pair([str(F(2)**i),str(F(10)**(3-i)),str(i)])
    assert loc('tbody tr').count() == 6
    loc('[data-coordinate="0"]').fill('1/')
    click('language')
    page.reload()
    assert loc('[data-coordinate="0"]').input_value() == '1/'
    shot('08-reparto')
    click('language')
    js("go('workshop/solveErrors')")
    for i, row in enumerate([['1','13','19'],['3','7','8'],['2','23/2','23/4'],
                             ['2','19','17'],['1','11','6'],['3','29/4','29/5']]):
        fill(row)
        click('tryLab')
        page.reload()
        assert loc('.good').count() == 1
        formula=['65/5','−7','2 · 11 = 22','152/8','−11','4y = 29'][i]
        for lang in ['es','en']:
            success=loc('.good').inner_text()
            assert ('¡Correcto!' if lang=='es' else 'Correct!') in success
            assert ('paso ' if lang=='es' else 'step ')+row[0] in success
            assert all(item in success for item in [formula,'= '+row[1], '= '+row[2]])
            assert ('no satisface' not in success and 'does not satisfy' not in success)
            assert js("!document.querySelector('.good').textContent.includes(tr(messages[error4[state.paths.solveErrors.index][0]]))")
            if i==2 and lang=='es':
                shot('11-errores')
            if i==5 and lang=='es':
                shot('R4-E19')
            if i==5 and lang=='en':
                shot('R4-E19-en')
            click('language')
        click('moreLab')
    assert js('events().length') == total
    print('PASS R4 six corrections, explanations and transfer values in both languages')
    start('same')
    fill(['0,5','8','2/4','8','8','1/2'])
    submit()
    assert js('current().error&&!current().order')
    assert 'otra fila' in loc('#msg2').inner_text()
    shot('10-repetida')
    fill(['3','4/3'], 2)
    submit()
    assert js("current().answers[0]==='0,5'&&current().order&&!events().at(-1).independent")
    start('different')
    fill(solution())
    shot('09-parejas')
    submit()
    assert js("!progress(skills['4.4']).covered.has('4.4.general')")
    start('general')
    click('language')
    fill(solution())
    submit()
    shot('13-english')
    print('PASS investigations, graph keyboard and pointer, 6 lab cases, duplicate recovery and transfer')

    # Force the initial bank to run out. Continue through new, independently
    # solved exercises. No previous starter or laboratory earns credit here.
    js("""()=>{
        state=fresh();
        for(const a of bank.values())if(a.skill[0]==='4'&&!a.source){
          state.records.push({...(a.steps?{step:0,calc:['','']}:{}),key:a.key,stage:2,answers:a.inputs.map(()=>''),help:3,open:false,
            error:false,checked:false,order:0});
        }
        go('space/4')
    }""")
    for skill, variant, required in [('4.3', '', 4), ('4.2', 'algebraicExponent', 2),
                                    ('4.4', 'parametric', 2), ('4.1', '', 5),
                                    ('4.2', '', 5), ('4.4', '', 4)]:
        extra = bool(variant) or skill == '4.3'
        js("id=>go('skill/'+id)",skill)
        if variant:
            loc('#variant').select_option(skill+'.'+variant)
        click('begin/'+skill+'/2')
        first = js('current().key')
        click('help')
        click('help')
        click('toggle')
        page.reload()
        assert js("current().help===2&&!current().open")
        click('help')
        click('next')
        assert js('current().key') != first
        for i in range(required+1):
            r = js('current()')
            assert r['source'] and not r['help']
            page.reload()
            assert js('current()') == r
            row = solution()
            if js("!!bank.get(current().key).steps"):
                fill(row[:-2])
                submit()
                fill(row[-2:],len(row)-2)
            else:
                fill(row)
            submit()
            assert js('current().order&&events().at(-1).independent')
            assert js("([s,x])=>progress(skills[s],x).level",[skill,extra]) == (
                3 if i == required else 2 if i == required-1 else 1), (skill,variant,i,r,js("events().slice(-6)"))
            if extra:
                assert js('count(core)') == 0
            if i < required:
                click('next')
        click('next')
        click('help')
        click('help')
        assert js("([s,x])=>progress(skills[s],x).level",[skill,extra]) == 3
    assert js("count(core)===3&&core.length===23&&count(bySpace(4,core),3)===3")
    click('progress')
    shot('12-progreso')
    print('PASS initial exhaustion, analogous retries, persistence, coverage, consolidation and 3/23')

    # Round-trip real save files, including a partial coordinate and the
    # post-migration validators. The homework is never replaced on failure.
    js("go('workshop/same')")
    try_pair(['5','2.4'])
    loc('[data-coordinate="1"]').fill('7/')
    click('save')
    saved = js('state')
    with page.expect_download() as download:
        click('export')
    data = json.loads(download.value.path().read_text())
    assert data == saved

    def upload(data):
        loc('#file').set_input_files({'name':'test.json','mimeType':'application/json',
                                      'buffer':json.dumps(data).encode()})
    for change in ['pair','source','version']:
        copy = json.loads(json.dumps(data))
        if change == 'pair':
            copy['paths']['same']['rows'][0][1] = '2.41'
        elif change == 'source':
            copy['records'][-1]['source'][1] += 1
        else:
            copy['version'] = 4
        upload(copy)
        loc('#importStatus').get_by_text('inválido', exact=False).wait_for()
        assert js('state') == saved
    click('language')
    upload(data)
    click('confirm')
    page.reload()
    assert js('state') == saved

    old = context.new_page()
    prior = subprocess.check_output(['git','show',base+':logaritmosMYP5.html'],cwd=root)
    old.route(url,lambda r:r.fulfill(body=prior,content_type='text/html'))
    js("localStorage.clear()")
    old.goto(url)
    original = old.evaluate("""()=>{
        state=fresh();state.lang='en';state.large=true;
        state.explore['2.3'].first='5/';state.labs['1.2'].prediction='2/';
        state.workshop.powers.prediction='-3/';
        for(const a of [available('3.1')[0],reserve('3.3.nested'),reserve('3.4.advanced')]){
          start(a,1);
          current().answers=a.inputs.map(f=>String(f.expected));
          Object.assign(current(),{checked:true,order:state.records.length});
        }
        start(reserve('3.4.repair'),1);
        Object.assign(current(),{help:2,open:true,error:true});
        current().answers[4]='4/';
        save();return [state,events()]
    }""")
    old.close()
    page.reload()
    assert original[0]['version']==4
    assert js('state') == {**original[0], 'version':9, 'prep': migrated_prep(original[0]), 'world':js('newWorld()'), 'perspective':js('newPerspective()'), 'paths':js('newPaths()')}
    assert js('events()') == original[1]
    assert not errors, errors
    print('PASS export/import, corrupt saves, real v4 main draft, old core and extra reserves')

    for width,height in [(1280,800),(1366,768)]:
        page.set_viewport_size({'width':width,'height':height})
        js("""()=>{
          state=fresh();
          for(const lang of ['es','en']){
            state.lang=lang;
            for(const a of bank.values())if(a.skill[0]==='4'&&!a.source){
              for(const stage of [0,1,2]){
                const r={key:a.key,stage,help:3,open:true,answers:a.inputs.map(()=>''),step:0,calc:['','']};
                const view=work(r);
                if(/undefined|NaN|Infinity|&lt;m[irosn]/.test(view))throw Error(a.key);
                main.innerHTML=view;
                if(stage===2&&main.querySelector('.guideSteps'))throw Error('guide '+a.key);
                if(stage!==0)continue;
                if(document.documentElement.scrollWidth>innerWidth)throw Error(a.key);
                for(const m of main.querySelectorAll('math')){
                  if(m.getBoundingClientRect().right>m.closest('.box').getBoundingClientRect().right)
                    throw Error('overflow '+a.id+' '+m.textContent);
                }
              }
            }
          }
        }""")
        print('PASS laptop ES/EN and Nova',width,height)
    assert not errors,errors
    print('PASS offline, no page errors or external requests')
    context.close()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    print(browser.version)
    run(browser)
    browser.close()
