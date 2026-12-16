"""python3 tests/i4.py [--screens validacion/I4] · local Chromium, offline."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from math import isclose, log10
from pathlib import Path
import re
import shutil
import subprocess

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
base = '94b0613177c317538864ae92477c145d380e1cef'
url = 'https://offline.test/logaritmosMYP5.html'
parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
args = parser.parse_args()


def number(x):
    return F(str(x).replace(',', '.'))


def close(a, b, tol=1e-6):
    assert isclose(a, b, abs_tol=tol, rel_tol=1e-7), (a, b)


def rates(ts, qs):
    spans = [b-a for a, b in zip(ts, ts[1:])]
    diffs = [(b-a)/d for a, b, d in zip(qs, qs[1:], spans)]
    factors = [float(b/a)**(1/d) for a, b, d in zip(qs, qs[1:], spans)]
    additive = len(set(diffs)) == 1
    geometric = all(isclose(f, factors[0]) for f in factors)
    rule = ('both' if additive else 'grow' if factors[0] > 1 else 'decay') if geometric else (
        'add' if additive else 'irregular')
    return diffs, factors, rule


def solve(row):
    # Only task data, text and rendered marks enter this oracle. No solution metadata.
    skill, kind = row['variant'][:3], row['variant'][4:]
    data, labels = row['data'], row['labels']
    if skill in ['5.1', '5.4']:
        ts, qs = data[:2]
        qs = list(map(number, qs))
        assert list(map(int, row['table'][0])) == ts
        for cell, q in zip(row['table'][1], qs):
            if cell != '?':
                assert number(cell) == q, (q, cell)
        diffs, factors, rule = rates(ts, qs)
        if skill == '5.1':
            if kind == 'percent':
                a = qs[1]/qs[0]
                assert qs[2] == qs[1]*a and qs[3] == qs[2]*a
                return [a, (a-1)*100, qs[2]*a, rule]
            start = int(re.search(r'(\d+) →', labels[0])[1])
            change = ('equal' if isclose(factors[-1],factors[0]) else
                      'up' if factors[-1] > factors[0] else 'down')
            ans = [diffs[ts.index(start)], diffs[-1], factors[0], factors[1], factors[-1], rule, change]
            assert rule == kind or kind == 'add' and rule == 'both'
            return ans
        logs = list(map(log10, qs))
        gap = row['table'][2].index('?')
        for i, v in enumerate(logs):
            if i != gap:
                close(number(row['table'][2][i]), v, .000501)
        assert data[2] == gap
        low, high = map(float, row['limits'])
        height = 100*(logs[gap]-low)/(high-low)
        # Compare actual rendered markers with continuously transformed coordinates.
        for chart in ['B', 'C']:
            assert len(row['marks'][chart]) == len(ts)-1
            for (x, y), i in zip(row['marks'][chart], [j for j in range(len(ts)) if j != gap]):
                close(x, 300*ts[i]/ts[-1])
                close(y, 163*(high-logs[i])/(high-low))
        assert kind in ['axes', 'slope'] or rule == dict(growth='grow', decay='decay', irregular='irregular')[kind]
        ans = [logs[gap], height, labels[2][0], factors[0], factors[-1], rule, 'BC',
               'no' if 'garantizado' in labels[7] else 'yes']
        ans.append(rule if rule != 'irregular' else 'more' if factors[-1] > factors[0] else 'less')
        if kind == 'slope':
            ans.extend([(logs[-1]-logs[0])/(ts[-1]-ts[0]), 'log'])
        return ans
    if skill == '5.2':
        base_value, family, e, k = data
        b = number(base_value)
        exp = family == 'exp'
        q = b**e
        if kind == 'graph':
            assert not row['leaks']
            return [family, b, q if exp else e, b**(-e)]
        if kind == 'swap':
            another = int(re.search(r'= ([-0-9]+)', labels[2])[1])
            return ([q, e] if exp else [e, q])+[b**another]
        if kind == 'domain':
            return (['all', 'pos'] if exp else ['pos', 'all'])+[1, q if exp else e]
        if kind == 'formal':
            return [k, k, q+k, 'swap']
        return ['up' if b > 1 else 'down']*2+[q]
    if kind == 'valid':
        return ['yes' if x > 0 else 'no' for x in data]+[log10(min(x for x in data if x > 0))]
    if kind == 'distance':
        a, b, c, d = map(number, data)
        return [b/a, d/c, 'same' if b/a == d/c else 'one' if b/a > d/c else 'two']
    lo, hi, target, read = data
    assert not row['leaks']
    close(row['marks']['scale'][0][0], 680*(log10(read)-lo)/(hi-lo))
    if kind == 'points':
        return [number(read), 100*(log10(target)-lo)/(hi-lo)]
    missing = row['ticks'].index('?')
    return [F(10)**(lo+missing), number(read), 10]


def bank_test(js):
    rows = js("""()=>{
      const rows=[],host=document.createElement('div');
      document.body.append(host);
      for(const f of families.filter(f=>f.skill.startsWith('5'))){
        for(let n=0;n<24;n++){
          const a=n<6?instance(f,n):reserveInstance(f,n-3);
          host.innerHTML=a.visual({order:0,selected:{}});
          const marks={};
          for(const chart of host.querySelectorAll('.chart')){
            marks[chart.dataset.chart]=[...chart.querySelectorAll('circle')].map(p=>[+p.getAttribute('cx'),+p.getAttribute('cy')]);
          }
          const ticks=[...host.querySelectorAll('[data-chart=scale] text[y="58"]')].map(x=>x.textContent);
          const limits=[...host.querySelectorAll('[data-chart=C] text[x="-14"]')].map(x=>x.textContent);
          rows.push({key:a.key,variant:a.variants[0],n,data:a.content,labels:a.inputs.map(f=>tr(f.label)),
            leaks:!!host.querySelector('circle[aria-label]'),marks,ticks,limits:[limits[0],limits.at(-1)],
            table:[...host.querySelectorAll('tr')].map(r=>[...r.querySelectorAll('td')].map(c=>c.textContent))});
        }
      }
      host.remove();return rows;
    }""")
    assert len(set(r['key'] for r in rows)) == len(rows) == 456
    counts = Counter(r['variant'] for r in rows)
    assert len(counts) == 19 and set(counts.values()) == {24}
    answers, patterns = {}, defaultdict(set)
    for row in rows:
        try:
            ans = solve(row)
        except Exception:
            print(row)
            raise
        answers[row['key']] = [str(x) for x in ans]
        patterns[row['variant']].add(tuple(answers[row['key']]))
    assert min(map(len, patterns.values())) >= 6, {k: len(v) for k, v in patterns.items()}
    codes = js("""answers=>{
      const codes=new Set();
      for(const f of families.filter(f=>f.skill.startsWith('5'))){
        const places=new Map();
        for(let n=0;n<24;n++){
          const a=n<6?instance(f,n):reserveInstance(f,n-3);
          const ans=answers[a.key],res=assess(a,ans);
          if(!correct(res))throw Error(JSON.stringify([a.key,ans,res]));
          a.inputs.forEach((field,i)=>{
            const bad=ans.slice();
            if(field.options){
              bad[i]=field.options.find(([k])=>k!==ans[i])[0];
              if(!places.has(i))places.set(i,new Set());
              places.get(i).add(field.options.findIndex(([k])=>k===ans[i]));
            }else bad[i]='-98765';
            const check=assess(a,bad);
            if(check[i]==='ok'||check.filter(c=>c!=='ok').length!==1)throw Error(a.key);
            codes.add(check[i]);
          });
        }
        for(const [i,set] of places)if(set.size===1)throw Error(f.id+' fixed choice '+i);
      }
      return [...codes];
    }""", answers)
    assert set(['E06','E07','E21','E22','E23','E24','E25','E26','E27','E32']) <= set(codes), codes
    print('PASS 114 starters + 342 reserves. Independent oracle, labels, SVG, single errors, diversity and E21–27/E32')
    return answers


def svg_test(js):
    rendered = js("""()=>{
      const host=document.createElement('div');
      document.body.append(host);
      const points=()=>[...host.querySelectorAll('circle')].map(p=>[+p.getAttribute('cx'),+p.getAttribute('cy')]);
      host.innerHTML=rail5(-2,3,[.01,.1,1,2,5,10,100,1000],'log');
      const rail=points();
      const labels=[...host.querySelectorAll('text[y="58"]')].map(t=>[t.textContent,+t.getAttribute('x')]);
      const warnings=[0,-1].map(q=>{try{rail5(-2,3,[q],'log')}catch(e){return e.message}});
      host.innerHTML=comparison5([0,1,3,4],[.1,1,100,1000],{selected:{}});
      const charts=[...host.querySelectorAll('.chart')].map(c=>[c.textContent,[...c.querySelectorAll('circle')].map(
        p=>[+p.getAttribute('cx'),+p.getAttribute('cy')])]);
      const functions=[];
      for(const base of [2,3,'1/2'])for(const e of [-2,1,3]){
        host.innerHTML=inversePlot5(base,e,'both');
        const svg=host.querySelector('svg'),m=svg.getScreenCTM();
        const curves=[...svg.querySelectorAll('svg svg path')].map(p=>p.getAttribute('d'));
        const x=[...svg.querySelectorAll('text[y="380"]')].map(t=>[+t.textContent,+t.getAttribute('x')]);
        const y=[...svg.querySelectorAll('text[x="-14"]')].map(t=>[+t.textContent,+t.getAttribute('y')-5]);
        functions.push([base,e,m.a,m.d,x,y,points(),curves]);
      }
      host.remove();return {rail,labels,warnings,charts,functions};
    }""")
    for (x, _), v in zip(rendered['rail'], [.01,.1,1,2,5,10,100,1000]):
        close(x, (log10(v)+2)*136)
    assert [v for v, _ in rendered['labels']] == ['0,01','0,1','1','10','100','1000']
    for i, (_, x) in enumerate(rendered['labels']):
        close(x, i*136)
    assert all('positivas' in msg for msg in rendered['warnings'])
    a, b, c = rendered['charts']
    assert 'Q (g) · log₁₀' in b[0] and 'log₁₀(Q) · lineal' in c[0]
    assert b[1] == c[1] and [x for x, _ in a[1]] == [0,75,225,300]
    for base_value, e, sx, sy, xs, ys, points, curves in rendered['functions']:
        scale = (xs[1][1]-xs[0][1])/(xs[1][0]-xs[0][0])
        close(sx*scale, sy*(ys[0][1]-ys[1][1])/(ys[1][0]-ys[0][0]))
        x0, y0 = dict(xs)[0], dict(ys)[0]
        b = number(base_value)
        for (x,y), (u,v) in zip(points, [(e,b**e),(b**e,e)]):
            close(x, x0+scale*u)
            close(y, y0-scale*v)
        for j, d in enumerate(curves[:2]):
            pairs = re.findall(r'[ML]([^ ]+) ([^ML]+)', d)
            assert len(pairs) > 750
            for u, v in pairs:
                x, y = (float(u)-x0)/scale, (y0-float(v))/scale
                if j:
                    assert x > 0
                    close(y, log10(x)/log10(b), 1e-5)
                else:
                    close(y, float(b)**x)
    print('PASS SVG geometry, unequal intervals, log ticks, 2 and 5, domain, B/C, inverse paths and screen units')


def progression(page, answers):
    js = page.evaluate
    # Finish each variant after using all initial solutions. Exercise the last reserve,
    # including a reload from a blank in-memory bank.
    assert js("""answers=>{
      state=fresh();
      if(core.filter(s=>available(s.id).length).length!==19||available('6.1').length)return false;
      for(const s of bySpace(5)){
        for(const a of available(s.id)){
          state.records.push({key:a.key,selected:{},stage:1,answers:a.inputs.map(()=>''),help:3,open:false,
            checked:false,error:false,order:0,...(a.steps?{calc:['',''],step:0}:{})});
        }
        const earn=v=>{
          const a=reserve(v);
          if(!a.source||!correct(assess(a,answers[a.key])))throw Error(v);
          state.records.push({key:a.key,selected:{},stage:2,answers:answers[a.key],help:0,open:false,error:false,
           checked:true,order:events().length+1,source:a.source,...(a.steps?{calc:['',''],step:0}:{})});
        };
        s.required.forEach((v,i)=>{
          earn(v);
          if(progress(s).level!==(i===s.required.length-1?2:1))throw Error(v);
        });
        if(extraVariants[s.id]){
          const v=s.id+'.'+extraVariants[s.id][0];
          for(let i=0;i<3;i++)earn(v);
          if(progress(s,true).level!==3||progress(s).level!==2)return false;
        }
        earn(s.required[0]);
        if(progress(s).level!==3)return false;
      }
      for(const f of families.filter(f=>f.skill.startsWith('5'))){
        const v=f.variants[0];let last;
        for(let a=reserve(v);a;a=reserve(v)){
          state.records.push({key:a.key,stage:2,help:2,open:true,order:0,checked:false,error:false,source:a.source,
             selected:{},answers:a.inputs.map(()=>''),...(a.steps?{calc:['',''],step:0}:{})});
          last=a;
        }
        if(last.source[1]!==20||reserve(v))throw Error(v);
      }
      go('progress');return count(core)===4&&state.records.length===456;
    }""", answers)
    before = js('state')
    page.reload()
    assert js('state') == before and js('count(core,3)') == 4
    assert js("""()=>{const bad=structuredClone(state);bad.records.at(-1).source[1]--;
      try{validate(bad);return false}catch{return true}}""")
    print('PASS 19/23 available, exhaustion, restoration of all 456 IDs, autonomy, later consolidation, separate extensions')


def migration(page, context):
    old = context.new_page()
    prior = subprocess.check_output(['git', 'show', base+':logaritmosMYP5.html'], cwd=root)
    old.route(url, lambda route: route.fulfill(body=prior,content_type='text/html'))
    old.goto(url)
    saved, events = old.evaluate("""()=>{
      state=fresh();
      start(available('1.1')[0],2);
      current().answers[0]='3';current().checked=true;current().order=1;
      for(const v of ['3.3.nested','4.4.different']){
        start(reserve(v),1);current().help=2;current().error=true;
      }
      current().answers[0]='7/';state.large=true;state.lang='en';
      state.paths.same.draft[0]='1/';save();
      return [validate(state),events()];
    }""")
    old.close()
    assert saved['version'] == 5
    page.reload()
    js = page.evaluate
    assert js('state') == {**saved, 'version':6, 'perspective':js('newPerspective()')}
    assert js('events()') == events
    print('PASS real main v5, I3a and I3b reserve drafts, help, settings and credit')


def interactions(page, answers):
    js, loc = page.evaluate, page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def fill(values):
        for i, v in enumerate(values):
            control = loc(f'[data-field="{i}"]')
            if control.evaluate("e=>e.tagName") == 'SELECT':
                control.select_option(str(v))
            else:
                control.fill(str(v))

    def submit():
        loc('form .primary').first.click()

    def shot(name, both=False):
        assert js('document.documentElement.scrollWidth<=innerWidth'), name
        if not args.screens:
            return
        args.screens.mkdir(parents=True, exist_ok=True)
        js('scrollTo(0,0)')
        page.screenshot(path=args.screens/(name+'.png'),full_page=True)
        if both:
            page.screenshot(path=args.screens/(name+'-vista.png'))

    def start(variant, n=0, stage=2):
        js("""([v,n,stage])=>{
          const a=available(v.slice(0,3)).find(a=>a.variants.includes(v)&&a.params===n);
          start(a,stage);
        }""", [variant,n,stage])
        key = js('current().key')
        return [f'{float(v):.3f}'.replace('.', ',') if '.' in v else v for v in answers[key]]

    def click_mark(pct):
        # Position in actual screen coordinates, through the outer SVG viewBox.
        x, y = loc('[data-place]').evaluate("""(s,pct)=>{
            const {direction,size,fixed}=s.dataset;
            const p=direction==='x'?new DOMPoint(size*pct/100,+fixed):new DOMPoint(+fixed,size*(1-pct/100));
            const {x,y}=p.matrixTransform(s.getScreenCTM());return [x,y];
        }""", pct)
        page.mouse.click(x,y)

    def reload_check():
        saved = js('state')
        page.reload()
        assert js('state') == saved and not js('issue')

    shot('18-progreso')
    js("()=>{state=fresh();go('skill/5.2')}")
    loc('#variant').select_option('5.2.formal')
    click('begin/5.2/0')
    assert js("bank.get(current().key).tags==='X'")
    shot('20-simetria')
    js("go('skill/5.4')")
    loc('#variant').select_option('5.4.slope')
    click('begin/5.4/0')
    shot('21-pendiente')

    js("()=>{state=fresh();go('home')}")
    click('space/5')
    shot('01-espacio')
    click('lens/5.1')
    assert not loc('.chart').count()
    fill([300])
    submit()
    loc('[data-lens=rule]').select_option('fixed')
    shot('02-laboratorio',True)
    loc('[data-lens=mode]').select_option(index=1)
    fill([400])
    submit()
    assert '×2' in loc('main').inner_text()
    loc('[data-lens=mode]').select_option(index=2)
    fill([25])
    submit()
    assert '25' in loc('table').inner_text()
    click('tools')
    click('lens/5.2')
    fill(['8','3'])
    submit()
    loc('[data-key="0-0"]').focus()
    page.keyboard.press('Enter')
    assert '3 ; 8' in loc('output').inner_text()
    loc('[data-key="1-0"]').click()
    assert '8 ; 3' in loc('output').inner_text()
    shot('05-inversas',True)
    loc('[data-lens=mode]').select_option(index=2)
    loc('[data-lens=index]').select_option(index=1)
    fill([2,'−1'])
    submit()
    loc('[data-lens=rule]').select_option('down')
    assert js('active5().mode===2') and loc('.good').count()==1
    reload_check()
    shot('06-fraccionaria',True)
    loc('[data-lens=mode]').select_option(index=1)
    fill(['1/3','-1'])
    submit()
    shot('14-explorador',True)
    click('tools')
    click('lens/5.3')
    assert not loc('.chart').count()
    fill(['10'])
    submit()
    loc('[data-lens=rule]').select_option('ratio')
    shot('08-escalas',True)
    for v, msg in [('0','Q > 0'),('-1','Q > 0'),('1001','ventana'),('3/','denominador')]:
        loc('#custom5').fill(v)
        click('custom5')
        assert msg in loc('main [role=alert]').inner_text(), (v,loc('main [role=alert]').inner_text())
    loc('[data-lens=mode]').select_option(index=1)
    fill([1])
    submit()
    loc('#custom5').fill('0,05')
    click('custom5')
    loc('[data-chart=linear] [data-point="4"]').click()
    loc('[data-chart=log] [data-point="2"]').focus()
    page.keyboard.press('Space')
    reload_check()
    assert loc('.chart output').all_inner_texts()==['10','2']
    shot('15-comparador',True)
    js("go('lens/5.4')")
    assert loc('.chart').count()==1 and not loc('[data-point]').count()
    fill(['10000','4'])
    click_mark(75)
    close(number(js('active5().answers[2]')),75,1)
    submit()
    assert loc('.chart').count()==3
    shot('10-introduccion',True)
    assert js('events().length') == 0
    js("go('space/5')")
    click('error5/resume')
    lab = [[3,'a','a'],[1,'a','a'],[2,'a','a'],[2,'a','a'],[1,'a','a'],[2,'a','a'],[3,'a','a'],
           ['pos','round','exact']]
    for i, v in enumerate(lab):
        fill(v)
        click('tryLab')
        assert loc('.good').count()==1
        if i==4:
            shot('16-errores')
        if i==7:
            shot('19-procedimiento')
        click('moreLab')
    assert js('events().length') == 0
    print('PASS free labs, calculator-independent examples, predictions, selections, keyboard, E26/window, 7 repairs + D.6')

    ans=start('5.1.percent',1,1)
    assert not loc('#calcA').count()
    fill(ans)
    shot('03-porcentajes')
    submit()
    assert js('current().order') == 1
    ans=start('5.1.irregular',1)
    fill(ans)
    submit()
    shot('04-intervalos')
    ans=start('5.2.swap',2,1)
    fill(ans)
    submit()
    shot('07-coordenadas')
    ans=start('5.3.points')
    assert not loc('.chart [aria-label][data-point]').count()
    assert js("getComputedStyle(document.querySelector('.marker')).visibility==='hidden'")
    fill(['0,5'])
    click_mark(80)
    reload_check()
    click('language')
    assert loc('[data-field="0"]').input_value()=='0,5'
    click('language')
    submit()
    assert js("current().error&&document.activeElement.dataset.field==='1'")
    shot('09-error',True)
    click_mark(float(number(ans[1])))
    submit()
    assert js("current().order&&!events().at(-1).independent")
    shot('09-corregido',True)
    click('next')
    assert js('current().stage===2&&current().help===0&&!current().error')
    fill(answers[js('current().key')])
    submit()
    assert js('events().at(-1).independent')
    ans=start('5.4.growth',1)
    assert js('document.querySelectorAll(".chart [data-point]").length')==10
    fill(['3/'])
    submit()
    assert not js('current().error')
    fill(ans)
    click_mark(float(number(ans[1])))
    loc('#calcA').fill('7')
    click('calc/0')
    assert loc('#calculation').inner_text().startswith('0,845')
    loc('[data-chart=A] [data-point="1"]').click()
    loc('[data-chart=B] [data-point="2"]').focus()
    page.keyboard.press('Enter')
    assert js("Object.keys(current().selected).length") == 2
    reload_check()
    submit()
    assert js("events().at(-1).independent")
    assert loc('[data-chart=B] output').inner_text()=='4 ; 16,2'
    shot('11-crecimiento',True)
    for variant, name in [('decay','12-decrecimiento'),('irregular','13-irregular')]:
        ans=start('5.4.'+variant,2)
        fill(ans)
        submit()
        assert js('current().order')
        shot(name,True)
    page.set_viewport_size({'width':1366,'height':768})
    start('5.4.axes',4)
    click('language')
    shot('17-autonomous',True)
    click('help')
    click('help')
    click('help')
    click('toggle')
    reload_check()
    key=js('current().key')
    click('next')
    assert js('current().key')!=key and js('current().stage')==2
    ans=answers[js('current().key')]
    fill(ans)
    loc('[data-field="0"]').fill('0.2')
    assert js("""()=>{
        const a=available('5.4').find(a=>a.variants[0]==='5.4.growth');
        return assess(a,['-0.7',...a.inputs.slice(1).map(f=>String(f.expected))])[0]==='precision5';
    }""")
    print('PASS placement via click and fields, feedback, language, supported retry, credit, calculator, precision')
    click('save')
    saved = js('state')
    with page.expect_download() as download:
        click('export')
    data=json.loads(download.value.path().read_text())
    assert data == saved

    def upload(obj):
        loc('#file').set_input_files({'name':'test.json','mimeType':'application/json',
                                      'buffer':json.dumps(obj).encode()})
    for key in ['version','mode','point','field']:
        copy=json.loads(json.dumps(data))
        if key=='version':
            copy['version']=5
        elif key=='mode':
            copy['perspective']['5.2']['mode']=3
        elif key=='point':
            copy['records'][-1]['selected']={'A':'99-1'}
        else:
            copy['perspective']['5.4']['answers'][1]=''
        upload(copy)
        loc('#importStatus').get_by_text('invalid',exact=False).wait_for()
        assert js('state') == saved and not loc('dialog').is_visible()
        js("document.querySelector('#importStatus').textContent=''")
    click('language')
    upload(data)
    click('confirm')
    reload_check()
    assert js('state')==saved
    print('PASS export, invalid imports preserve existing work, valid import and reload')


def layouts(page):
    js = page.evaluate
    for width,height in [(1280,800),(1366,768)]:
        page.set_viewport_size({'width':width, 'height':height})
        for lang in ['es','en']:
            checks=js(r"""lang=>{
              state=fresh();state.lang=lang;
              const errors=[];
              const check=name=>{
                const rect=e=>e.getBoundingClientRect();
                if(document.documentElement.scrollWidth>innerWidth)errors.push(name+' width');
                if(/undefined|NaN|=>|\[object Object\]/.test(main.innerText))errors.push(name+' content');
                for(const chart of main.querySelectorAll('.chart')){
                  const frame=rect(chart.firstElementChild),boxes=[];
                  if(frame.bottom>innerHeight+1)errors.push([name,'below fold',frame.bottom]);
                  for(const node of chart.querySelectorAll('text')){
                    const t=rect(node);
                    if(t.left<frame.left-1||t.right>frame.right+1||t.bottom>frame.bottom+1||t.top<frame.top-1)
                      errors.push([name,node.textContent,'clipped',t.left-frame.left,t.right-frame.right]);
                    if(boxes.some(b=>t.right>b.left&&t.left<b.right&&t.bottom>b.top&&t.top<b.bottom))
                      errors.push([name,node.textContent,'overlap']);
                    boxes.push(t);
                  }
                }
              };
              for(const f of families.filter(f=>f.skill.startsWith('5'))){
                for(const stage of [0,1,2]){
                  const a=instance(f,stage);
                  const r={stage,selected:{},answers:a.inputs.map(()=>''),checked:false,error:false,help:3,open:true,order:0,key:a.key,
                    ...(a.steps?{calc:['',''],step:0}:{})};
                  state.route='work/'+a.key;state.records=[r];render();
                  if(main.querySelectorAll('aside .notes span').length!==a.inputs.length)throw Error(a.key);
                  check(f.id+stage);
                }
              }
              for(const id of Object.keys(lab5Names)){
                state.route='lens/'+id;
                for(let m=0;m<(id==='5.4'?1:3);m++){
                  const w=state.perspective[id];
                  w.mode=m;w.answers.fill('1');w.shown=true;render();check(id+m);
                }
              }
              return errors;
            }""",lang)
            assert not checks, (width,lang,checks[:12])
        print('PASS ES/EN, three stages, full hints, lab modes, SVG labels and viewport',width,height)


def run(browser):
    context = browser.new_context(offline=True, viewport={'width':1280, 'height':800})
    errors = []
    context.on('request', lambda req: errors.append(req.url) if req.url != url else None)
    context.route('**/*', lambda route: route.fulfill(path=root/'logaritmosMYP5.html',
                                                       content_type='text/html; charset=utf-8'))
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(url)
    js, loc = page.evaluate, page.locator
    answers = bank_test(js)
    svg_test(js)
    migration(page, context)
    progression(page, answers)
    interactions(page, answers)
    layouts(page)
    assert not errors, errors
    print('PASS offline, no page errors or external requests')
    context.close()


with sync_playwright() as pw:
    path = pw.chromium.executable_path
    browser = pw.chromium.launch(executable_path=path if Path(path).exists() else shutil.which('chromium'))
    print(browser.version)
    run(browser)
    browser.close()
