"""Offline regression for space 1. Run with python3 tests/i2a.py [--screens DIR]."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path
import xml.etree.ElementTree as ET
import shutil

from playwright.sync_api import sync_playwright


parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
args = parser.parse_args()
html = Path(__file__).resolve().parents[1] / 'logaritmosMYP5.html'
url = 'https://offline.test/logaritmosMYP5.html'


def exponent(base, argument):
    # Independent exact check: b^p = a^q for a possible exponent p/q.
    b, a = Fraction(base), Fraction(argument)
    assert b > 0 and b != 1 and a > 0
    values = {Fraction(p, q) for q in range(1, 5) for p in range(-16, 17)
              if b**p == a**q}
    assert len(values) == 1
    return values.pop()


def oracle(item):
    skill, variant, params, captions = item
    if len(params)==1:
        def number(node):
            if node.tag=='mrow':
                return number(node[1])
            if node.tag=='mfrac':
                return number(node[0])/number(node[1])
            return Fraction(node.text)
        answers=[]
        for caption in captions:
            root=ET.fromstring(caption)
            b,a=number(root[0][1]),number(root[1])
            e=exponent(b,a)
            answers.append('negative' if e<0 else 'zero' if e==0 else 'small' if e<1 else 'one' if e==1 else 'large')
            assert (b<1)==variant.endswith('below')
        assert set(answers)==({'one','zero'} if variant.endswith('special') else {'negative','small','large'})
        return answers
    b, a, *rest = params
    if skill == '1.3':
        assert params.count('x') == 1
        assert variant.endswith(['Base', 'Arg', 'Exp'][params.index('x')])
        if b == 'x':
            assert Fraction(a) > 0 and Fraction(a) != 1 and Fraction(rest[0])
        else:
            assert Fraction(b) > 0 and Fraction(b) != 1
            if a != 'x':
                assert Fraction(a) > 0
        return params if variant.startswith('1.3.log') else [b, rest[0], a]
    if skill == '1.4':
        if Fraction(b) <= 0 or Fraction(b) == 1:
            assert variant == '1.4.base'
            return ['base']
        if Fraction(a) <= 0:
            assert variant == '1.4.arg'
            return ['arg']
    e = exponent(b, a)
    assert e == Fraction(rest[0])
    if skill == '1.4':
        return ['negative' if e < 0 else 'zero' if e == 0 else
                'small' if e < 1 else 'one' if e == 1 else 'large']
    if skill == '1.1':
        return [e]
    if variant == '1.2.meaning':
        return [e, 'power']
    if variant == '1.2.parts':
        return [b, a, e]
    assert variant == '1.2.operation'
    answers = ['root' if '<msup><mi>x' in c else 'power' if '<mo>=</mo><mi>x' in c
               else 'log' for c in captions]
    assert set(answers) == {'root', 'power', 'log'}
    return answers


def run(browser):
    context = browser.new_context(offline=True, viewport={'width': 1280, 'height': 800})
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda req: errors.append(req.url) if req.url != url else None)
    page.route(url, lambda route: route.fulfill(path=html, content_type='text/html; charset=utf-8'))
    page.set_default_timeout(3000)
    page.goto(url)
    js, loc = page.evaluate, page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        assert js('document.documentElement.scrollWidth <= innerWidth')
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(full_page=True, path=args.screens / (name + '.png'))

    items = js("""Object.fromEntries([...bank.values()].filter(a=>a.skill.startsWith('1.')).map(a=>
       [a.key,[a.skill,a.variants[0],a.params,a.inputs.map(f=>f.caption?.())]]))""")
    counts = Counter(item[1] for item in items.values())
    assert len(counts) == 19 and min(counts.values()) >= 4
    expected = {key: list(map(str, oracle(item))) for key, item in items.items()}
    assert js("""solutions=>Object.entries(solutions).every(([key,answer])=>{
      const a=bank.get(key);
      return correct(assess(a,answer))&&a.inputs.every((f,i)=>{
        const wrong=answer.slice();
        wrong[i]=f.type==='choice'?f.options.find(([k])=>k!==answer[i])[0]:'999999';
        return !correct(assess(a,wrong));
      });
    })""", expected)
    print('PASS exact oracle, single-field errors, distinct keys', len(items), counts)
    assert js("""()=>{
      const check=(id,params,ans,code)=>available(id).some(a=>
        JSON.stringify(a.params)===JSON.stringify(params)&&assess(a,ans).includes(code));
      return check('1.2',[3,9,2],['3','power'],'E01')
       && check('1.2',[3,9,2],['9','3','2'],'E02')
       && check('1.1',[2,'1/4',-2],['2'],'E03')
       && check('1.1',[2,1,0],['1'],'E04')
       && check('1.1',[4,2,'1/2'],['2'],'E05')
       && check('1.4',[0,3],['zero'],'E06')
       && check('1.1',['1/2',4,-2],['2'],'E07')
       && check('1.1',[2,'1/4',-2],['8'],'retry')
       && check('1.3',['x',9,2],['3','9','2'],'keepX')
       && check('1.3',['x',9,2],['1','9','2'],'E06')
       && available('1.3').some(a=>a.id==='discover.logExp'&&a.params[0]===2&&correct(assess(a,['2','0,125','x'])));
    }""")
    print('PASS E01–E07 and fallback')
    # Preserve the exact I1 keys, including partially entered fields and hints.
    old = {'version': 1, 'lang': 'en', 'large': False, 'route': 'work/exponent:3/1:27/1:',
           'records': [dict(key='exponent:3/1:27/1:', stage=1, answers=['6/'],
                            help=2, error=True, open=False, checked=False, order=0)]}
    js('v=>localStorage.setItem(STORAGE,JSON.stringify(v))', old)
    page.reload()
    assert js("state.version===9&&current().help===2&&current().error&&current().answers[0]==='6/'")
    js('localStorage.clear()')
    page.reload()
    print('PASS v1 migration')
    assert js("""()=>{
       const data=fresh(),old=[...bank.values()].filter(a=>a.legacy);
       const original=old.find(a=>a.variants.includes('1.4.special'));
       data.records=[{key:original.key,stage:2,answers:[original.inputs[0].expected],help:0,
          error:false,open:false,checked:true,order:1}];
       state=validate(data);
       const p=progress(skills['1.4']);
       const valid=p.covered.has('1.4.special')&&p.independent===1;
       state=fresh();go('home');return valid;
    }""")
    for lang in ['es','en']:
        assert js("""lang=>{
            state.lang=lang;
            const wrapper=document.createElement('div');
            wrapper.innerHTML=example(powers.negative.lesson,powers.negative.sample());
            const fraction=wrapper.querySelector('mfrac');
            if(!fraction||!fraction.querySelector('msup'))return false;
            wrapper.innerHTML=powers.fraction.sample();
            return wrapper.querySelectorAll('math').length===2&&!!wrapper.querySelector('msqrt');
        }""",lang)
    js("()=>{state.lang='es';go('home')}")
    print('PASS previous 1.4 evidence and intermediate examples in both languages')
    click('space/1')
    shot('espacio')
    click('skill/1.2')
    click('begin/1.2/0')
    assert loc('.bridge').count()==2
    for expr in loc('.bridge').all():
        colors=[node.evaluate('el=>getComputedStyle(el).color') for node in expr.locator('msup > *, msub > :last-child, msub + *, msub + * + mo + *').all()]
        assert len(set(colors))==3 and colors[0]==colors[2] and colors[1]==colors[-1]
    shot('concepto')
    click('skill/1.2')
    click('lab/1.2')
    click('reveal')
    assert not js("state.labs['1.2'].revealed")
    prediction = loc('[data-lab=prediction]')
    prediction.fill('8')
    click('reveal')
    assert loc('.good').count()
    loc('[data-lab=value]').select_option('0')
    assert not js("state.labs['1.2'].revealed")
    assert js("JSON.stringify(labTriple('1.2',state.labs['1.2'].previous))==='[2,8,3]'")
    page.reload()
    assert loc('main').get_by_text('Resultado anterior').count()
    prediction.fill('1/4')
    click('reveal')
    loc('input[value=right]').check()
    shot('maquina')
    click('language')
    page.reload()
    assert js("state.lang==='en'&&state.labs['1.2'].conclusion==='right'")
    click('language')
    page.set_viewport_size({'width': 1366, 'height': 768})
    click('space/1')
    click('skill/1.4')
    click('lab/1.4')
    for base, sign, x in [('0', 'negative', 90), ('1', 'positive', 330)]:
        loc('[data-lab=base]').select_option(base)
        assert not loc('.bridge').count()
        if base=='1':
            assert js("labTriple('1.4',state.labs['1.4'].previous)[2]===-2")
            assert 'argumento 1' in loc('aside').inner_text()
        loc(f'input[value={sign}]').check()
        click('reveal')
        assert loc('.good').count() and loc('svg[aria-label^="x ="] circle').get_attribute('cx') == str(x)
    loc('input[value=right]').check()
    shot('signo')
    assert js("""()=>{
      const data=JSON.parse(JSON.stringify(state));validate(data);
      data.labs['1.4'].value=80;
      try{validate(data);return false}catch{return events().length===0}
    }""")
    print('PASS predictions, parameter changes, conclusions, ES/EN and persistence')
    click('space/1')
    click('skill/1.3')
    loc('#variant').select_option('1.3.logBase')
    click('begin/1.3/1')
    shot('conversion')
    loc('[data-field="0"]').focus()
    page.keyboard.type('x')
    page.keyboard.press('Tab')
    page.keyboard.type('9')
    page.reload()
    click('language')
    assert js("current().answers.join()==='x,9,'")
    loc('[data-field="2"]').fill('4/2')
    loc('[data-field="2"]').press('Enter')
    assert js("events().length===1&&events()[0].independent")
    click('language')
    click('next')
    click('help')
    click('help')
    click('help')
    previous = js('current().key')
    click('next')
    assert js("key=>current().key!==key&&bank.get(current().key).id===bank.get(key).id", previous)
    print('PASS keyboard, template, exact equivalence and analogous retry')
    # Isolated journeys through the actual submit handler with independent solutions.
    for skill in ['1.1','1.2','1.3','1.4']:
        js('()=>{state=fresh();go("home")}')
        click('space/1')
        click('skill/'+skill)
        click('begin/'+skill+'/2')
        needed = sum(1 for v in counts if v.startswith(skill+'.'))
        seen = set()
        for step in range(needed+1):
            key = js('current().key')
            assert key not in seen
            seen.add(key)
            js("""answers=>{
                for(const [i,value] of answers.entries()){
                  const fields=[...document.querySelectorAll('[data-field="'+i+'"]')];
                  if(fields[0].type==='radio')fields.find(el=>el.value===value).click();
                  else {fields[0].value=value;fields[0].dispatchEvent(new Event('input',{bubbles:true}))}
                }
                document.querySelector('form').requestSubmit();
            }""",expected[key])
            assert js('current().order') == step+1
            level = js('id=>progress(skills[id]).level', skill)
            assert level == (1 if step+1 < needed else 2 if step+1 == needed else 3), (skill, step, key, level)
            if step<needed:
                # The autonomous entry chooses outstanding variants first.
                click('skill/'+skill)
                click('begin/'+skill+'/2')
        page.reload()
        assert js('id=>progress(skills[id]).level===3',skill)
        print('PASS coverage, autonomy and consolidation',skill)
    # Exercise the default learning path from a blank save without choosing a variant.
    js('()=>{state=fresh();go("home")}')
    click('continue')
    for value, stage in [('3', 0), ('5', 1), ('3', 2)]:
        assert js('current().stage') == stage
        loc('input[type=text]').fill(value)
        loc('button[type=submit]').click()
        click('next')
    assert js("current().stage===0 && bank.get(current().key).variants[0]==='1.1.zero'")
    click('skill/1.1')
    loc('#variant').select_option('1.1.fractionBase')
    click('language')
    assert loc('#variant').input_value() == '1.1.fractionBase'
    click('language')
    click('begin/1.1/1')
    loc('input[type=text]').fill('2')
    loc('button[type=submit]').click()
    click('help')
    shot('exponente')
    assert js('current().error && current().help===1')
    print('PASS default journey, variant selector and error recovery')
    # Render every template in both languages and all three stages.
    js("""()=>{
        for(const lang of ['es','en']){
          state.lang=lang;
          for(const a of bank.values()){
            if(a.skill[0]!=='1')continue;
            for(const stage of [0,1,2]){
              const view=work({key:a.key,stage,help:3,open:true,answers:a.inputs.map(()=>'')});
              if(/undefined|NaN|Infinity/.test(view))throw Error(a.key);
            }
          }
        }
    }""")
    print('PASS ES/EN rendering including all help levels')
    # Recover an exhausted save by exercising the real selector and submit handler.
    for skill in ['1.1','1.2','1.3','1.4']:
        js("""id=>{
          state=fresh();
          available(id).filter(a=>!a.source).forEach((a,i)=>state.records.push({
            key:a.key,stage:2,answers:a.inputs.map(f=>String(f.expected)),order:i+1,
            help:i%2?2:0,error:i%2===0,checked:true,open:false}));
          go('skill/'+id);
        }""",skill)
        page.reload()
        seen=set()
        required=js('id=>skills[id].required',skill)
        for i, variant in enumerate(required+[required[0]]):
            loc('#variant').select_option('1.4.base' if variant=='1.4.arg' else variant)
            click('begin/'+skill+'/2')
            key=js('current().key')
            assert js('Boolean(current().source)') and key not in seen
            seen.add(key)
            item=js("""()=>{const a=bank.get(current().key);return [a.skill,a.variants[0],a.params,a.inputs.map(f=>f.caption?.())]}""")
            answers=list(map(str,oracle(item)))
            page.reload()
            assert js('current().key')==key
            if len(item[2])==1:
                assert len(answers)>=2
                loc('input[data-field="0"][value="'+answers[0]+'"]').check()
                loc('button[type=submit]').click()
                assert not js('current().order')
            for j,answer in enumerate(answers):
                field=loc(f'[data-field="{j}"]')
                if field.first.get_attribute('type')=='radio':
                    loc(f'[data-field="{j}"][value="{answer}"]').check()
                else:
                    field.fill(answer)
            loc('button[type=submit]').click()
            assert js('id=>progress(skills[id]).level',skill)==(1 if i+1<len(required) else 2 if i+1==len(required) else 3)
            click('skill/'+skill)
        assert js("""()=>{const copy=structuredClone(state);validate(copy);
           copy.records.at(-1).source[1]+=3;
           try{validate(copy);return false}catch{return true}}""")
        print('PASS exhausted initial catalogue, new evidence, reload and consolidation',skill)
    assert not errors, errors
    print('PASS offline; no page errors or external requests')
    context.close()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    run(browser)
    browser.close()
