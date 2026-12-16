"""python3 tests/i5.py [--screens validacion/I5/capturas] · Chromium offline."""
from collections import Counter, defaultdict
from pathlib import Path
from math import ceil, log, log10, exp, isclose
import argparse
import json
import shutil
import subprocess
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = 'https://offline.test/logaritmosMYP5.html'
base = '074f9d1839dd4871dba347bf0c6a65c992e645db'
parser = argparse.ArgumentParser()
parser.add_argument('--screens', type=Path)
args = parser.parse_args()


def compare(a, b):
    return 'up' if a > b else 'down' if a < b else 'equal'


def investigation(kind, data, n, gap, letter, linear_max):
    x, y = data
    last = len(x)-1
    assert all(a < b for a, b in zip(x, x[1:]))
    if kind == 'sound':
        assert min(y) < 0 and 0 in y and max(y) > 0
        assert all(i > 0 and isclose(10*log10(i*1e12), level, abs_tol=1e-10)
                   for i, level in zip(x, y))
        start = ['ref', 'i', y[2]-y[1], x[4]/x[3], log10(x[2]*1e12)]
        pos = 20*log10(x[gap]*1e13)
        end = [y[gap]-y[0], compare(y[gap]-y[gap-1], 10), letter]
    else:
        from math import floor
        low, high = floor(log10(min(y))), ceil(log10(max(y)))
        high += high-low < 2
        pos = 100*(log10(y[gap])-low)/(high-low)
        rates = [exp(log(b/a)/(v-u)) for u, v, a, b in zip(x, x[1:], y, y[1:])]
        if kind == 'decay':
            h = x[y.index(y[0]/2)]
            assert all(isclose(q, 100*2**(-t/h)) for t, q in zip(x, y))
            start = ['lost', 'y', y[gap]/y[0], x[4]-x[3], log10(y[last])]
            i = 1+n%4
            j = (i+2)%5
            end = [h, x[gap]/h, compare(y[i]/y[i+1], y[j]/y[j+1])]
        else:
            change = next((i for i, f in enumerate(rates) if not isclose(f, rates[0])), last)
            if kind == 'cases':
                assert len(set(b-a for a, b in zip(x, x[1:]))) > 1
                start = ['new', 'd', y[4]-y[3], rates[2], log10(y[gap])]
                end = [rates[-1], compare(rates[-1], rates[-2]), x[change]]
            else:
                video = kind == 'video'
                start = ['new' if video else 'count', 'h', rates[0], rates[-1], log10(y[gap])]
                if video:
                    assert 2 <= change < last and all(b > a for a, b in zip(y, y[1:]))
                    assert all(a > b > 1 for a, b in zip(rates[change-1:], rates[change:]))
                end = [y[-1]-y[-2] if video else rates[-1],
                       'equal' if isclose(rates[-1], rates[0]) else compare(rates[-1], rates[0]), x[change]]
    if n%3 == 2:
        start[0] = dict(cases='mean', video='ratio', micro='ratio', sound='lower', decay='cycles')[kind]
    if linear_max:
        pos = 100*(x[gap] if kind == 'sound' else y[gap])/linear_max
    return start+[pos, letter]+end+['yes' if n % 2 else 'no']


def solve(row):
    # No answer keys, HTML solution functions, hints or checks are used to solve.
    k, d, n, transfer = (row[i] for i in ('kind', 'data', 'n', 'transfer'))
    if row['skill'] == '6.4':
        return investigation(k, d, n, row['gap'], row['letter'], row['linearMax'])
    if k == 'level':
        ref, ratio = d
        value = ratio * 10**ref
        return ['lt' if ratio < 1 else 'gt' if ratio > 1 else 'eq', 10*(log10(value)-ref), 'b']
    if k == 'intensity':
        ref, level = d
        return [10**(level/10), 10**(ref+level/10)*(4 if transfer else 1), 'i']
    if k == 'factor':
        ref, level, change = d
        ratio = 10**((level+change)/10)/10**(level/10)
        return [level if transfer else change, ratio, 'start' if ratio < 1 else 'end']
    if k == 'double':
        ref, level = d
        initial = 10**(ref+level/10)
        A = 10*log10(2*initial/10**ref)
        B = level*2
        return [A, B, 10**(ref+B/10)/initial/(2 if transfer else 1), 'A' if A > B else 'B']
    if row['skill'] == '6.2':
        q, rate, goal, recover = d
        assert recover == transfer
        natural = k == 'algae'
        factor = exp(rate/100) if natural else (100+rate)/100
        time = log10(goal/q)/log10(factor)
        periods = 1
        while q*factor**periods < goal and not isclose(q*factor**periods, goal, rel_tol=1e-14):
            periods += 1
        assert q*factor**(periods-1) < goal
        return ['e' if natural else 'a', q if transfer else factor, time,
                dict(interest='y', algae='d').get(k, 'h'), periods, q*factor**(periods-1),
                q*factor**periods, 'yes' if n % 2 else 'no']
    if k in ('loss', 'amount'):
        q, rate, cycles, recover = d
        f = 1-rate/100
        final = q
        for _ in range(cycles):
            final *= f
        return [f]+([q] if recover else [])+(
            [(q-final)/q*100, final/q*100] if k == 'loss' else [final, 'g', ceil(log((15+n)/100, f))])
    if k == 'time':
        q, c, goal, discrete = d
        time = log(q/goal)/-c
        return [time, 'h', 2*ceil(time/2) if discrete else q*exp(c)]
    if k == 'half':
        q, h, time, target, recover = d
        return ([h] if recover else [])+[time/h, q*exp(-log(2)*time/h), log(q/target, 2)*h]
    assert k == 'cooling' and row['extra']
    ambient, excess, f, lo, hi, interval = d
    assert ambient < lo < hi < ambient+excess
    first, last = (log(excess/(temp-ambient), 1/f) for temp in (hi, lo))
    return [ambient+excess, ambient, first]+([last, last-first] if interval else [])


def catalogue(js):
    rows = js("""()=>{
      const rows=[];
      for(const f of families.filter(f=>f.skill[0]==='6')){
        for(let i=0;i<=f.limit+3;i++){
          const a=i<6?instance(f,i):reserveInstance(f,i-3);
          const graph=a.case?a.graphPair({step:2,selected:{}}):'';
          const dom=document.createElement('div');dom.innerHTML=graph;
          const svg=dom.querySelector('[data-place]');
          rows.push({key:a.key,kind:a.kind,skill:a.skill,data:a.content,n:a.params,
            transfer:a.transfer,extra:a.tags==='X',gap:a.gap,letter:[...dom.querySelectorAll('.chart svg')].find(el=>el.getAttribute('aria-label')?.includes('log₁₀'))?.closest('[data-chart]').dataset.chart,
            linearMax:!svg||svg.getAttribute('aria-label').includes('log₁₀')?null:a.sonic?1e-8:
              Number([...svg.querySelectorAll('text[text-anchor=end]')].at(-1).textContent),
            options:a.inputs.map(f=>f.options?.map(([v])=>v))});
        }
      }return rows;
    }""")
    keys, positions, answers = set(), defaultdict(set), {}
    assert len(rows) == 13*24+5*12
    assert {bool(r['linearMax']) for r in rows if r['skill']=='6.4'} == {False, True}
    for row in rows:
        k, n = row['kind'], row['n']
        assert row['key'] not in keys
        keys.add(row['key'])
        ans = solve(row)
        assert len(ans) == len(row['options'])
        for i, (options, result) in enumerate(zip(row['options'], ans)):
            if options:
                positions[k, i].add(options.index(str(result)))
        answers[row['key']] = [str(x) for x in ans]
    assert all(len(s) > 1 for s in positions.values()), positions
    js("""answers=>{
      for(const f of families.filter(f=>f.skill[0]==='6')){
        for(let i=0;i<=f.limit+3;i++){
          const a=i<6?instance(f,i):reserveInstance(f,i-3),v=answers[a.key];
          const results=assess(a,v);
          if(!correct(results))throw Error([a.kind,i,v,results]);
          for(const [j,field] of a.inputs.entries()){
            const bad=field.options?field.options.find(([k])=>k!==v[j])[0]:'-9999999';
            if(checkField(field,bad,v)==='ok'||!formatIssues.includes(checkField(field,'',v)))throw Error([a.kind,j]);
          }
        }
      }
    }""", answers)
    print('PASS independent oracle', len(rows), 'tasks,', sum(map(len, answers.values())),
          'fields,', len(positions), 'varying choice positions')
    return answers


def diagnostics(js):
    assert js("""()=>{
      const task=(k,n=0)=>instance(families.find(f=>f.id==='world.'+k),n);
      const test=(k,i,v,n=0)=>checkField(task(k,n).inputs[i],v,[]);
      for(const raw of ['0','-1e-13','1e-12','1e-14','1e-30','1/0','Infinity','1e-999'])
        if(test('intensity',1,raw,1)==='ok')throw Error(raw);
      for(const raw of ['1e-13','1,0E−13','10⁻¹³','1 × 10^−13','1/10000000000000','0.0000000000001'])
        if(test('intensity',1,raw,1)!=='ok')throw Error(raw);
      return test('level',1,'0',1)==='ok'&&test('level',1,'−10',2)==='ok'&&
        test('level',1,String(10*Math.log(200000)))==='E08'&&
        test('intensity',2,'b')==='unit6'&&test('factor',1,'100')==='ok'&&
        test('factor',1,'0,001',1)==='ok'&&test('factor',1,'1000',2)==='ok'&&
        test('double',0,'43,01')==='ok'&&test('double',1,'80')==='ok'&&test('double',0,'80')==='E28'&&
        test('interest',2,'10,34')==='ok'&&test('interest',4,'10')==='E31'&&test('interest',4,'11.00001')==='E31'&&
        test('views',2,'8.90')==='ok'&&test('views',4,'9')==='ok'&&
        test('interest',4,'2',3)==='ok'&&test('interest',4,'4',6)==='ok'&&test('interest',4,'3',9)==='ok'&&
        test('interest',0,'rate')==='E22'&&test('interest',0,'linear')==='E21'&&test('interest',7,'yes')==='E32'&&
        test('loss',0,'0.75')==='E29'&&test('half',0,'2')==='E30'&&test('cooling',0,'80')==='ok'&&
        test('cooling',1,'20')==='ok'&&periods6(3+Number.EPSILON*2)===3&&periods6(3.000000001)===4;
    }""")
    print('PASS precision, units, diagnostics, signs, scientific equivalence and exact/near thresholds')


def progression(js, answers):
    assert js("""solutions=>{
      const level=id=>progress(skills[id]).level;
      const submit=()=>main.querySelector('form').requestSubmit();
      const finish=(a,help=0,error=false)=>{
        start(a,2);
        const r=current(),values=solutions[a.key];
        r.help=help;r.error=error;
        for(const [i,end] of a.steps.entries()){
          r.answers.splice(a.steps[i-1]||0,end-(a.steps[i-1]||0),...values.slice(a.steps[i-1]||0,end));
          submit();if(r.step!==i+1)throw Error([a.id,i]);
        }
        if(a.case){
          if(r.order)throw Error('premature credit');
          r.reflection.draft='Evidencia · '+a.content[1].join(', ');
          submit();
          if(!r.reflection.seen||r.order)throw Error('model');
          r.reflection.checks.fill(true);
        }else r.answers=values.slice();
        submit();if(!r.order)throw Error(a.id);
        validate(structuredClone(state));
      };
      for(const s of bySpace(6).slice(0,3)){
        state=fresh();
        const id=s.id;
        for(let i=0;i<5;i++){
          finish(choose(id,2,null,s.required[0]));
          if(level(id)!==1)throw Error('manual '+id);
        }
        for(const v of s.required.slice(1)){
          const a=choose(id,2);
          if(a.variants[0]!==v||!a.transfer)throw Error(v);
          finish(a);
        }
        if(level(id)!==2)throw Error('coverage');
        finish(choose(id,2),2);
        if(level(id)!==2)throw Error('support');
        finish(choose(id,2));
        if(level(id)!==3)throw Error('consolidation');
      }
      state=fresh();
      for(let i=0;i<3;i++)finish(choose('6.3',2,null,'6.3.cooling'));
      if(level('6.3')!==0||progress(skills['6.3'],true).level!==3)return false;
      for(const f of families.filter(f=>f.skill[0]==='6')){
        state=fresh();
        for(const a of available(f.skill).filter(a=>a.id===f.id&&!a.source)){
          start(a,1);current().help=3;
        }
        const next=choose(f.skill,2,null,f.variants[0]);
        if(!next.source||record(next.key))throw Error(f.id);
        finish(next);
        if(!events()[0].independent)throw Error('no recovery');
      }
      for(const route of [
         [[0,2,1],[1,3,1],[2,1,2],[0,0,2],[3,2,2],[3,0,3]],
         [[0,0,1],[0,0,1],[1,2,2],[1,0,2],[2,0,3],[3,3,3]],
         [[0,0,1],[1,0,2],[2,2,2],[2,0,3]],
         [[0,2,1],[1,2,1],[2,2,1],[3,2,1],[4,2,1],[1,0,2],[4,0,3]],
         [[0,-1,1],[1,1,2],[2,-1,2],[3,0,3]]]){
        state=fresh();
        const used=new Set();
        for(const [index,help,want] of route){
          const a=choose('6.4',1,null,topics6[index]);
          if(used.has(a.key))throw Error('repeat');
          used.add(a.key);
          finish(a,Math.max(help,0),help===-1);
          if(level('6.4')!==want)throw Error([index,help,want,level('6.4')]);
          const prior=events().length;
          start(a,0);submit();
          if(events().length!==prior)throw Error('review credit');
        }
      }
      return true;
    }""", answers)
    print('PASS manual and recommended coverage, reserves, Extras and 5 case mastery sequences')


def migration(context, page):
    old = context.new_page()
    prior = subprocess.check_output(['git', 'show', base+':logaritmosMYP5.html'], cwd=root)
    old.route(url, lambda route: route.fulfill(body=prior, content_type='text/html'))
    old.goto(url)
    saved, events = old.evaluate("""()=>{
      state=fresh();
      for(const id of ['1.1','2.1','3.1','4.1','5.1']){
        const f=families.find(f=>f.variants[0]===skills[id].required[0]);
        const extra=reserveInstance(f,19);bank.set(extra.key,extra);
        for(const a of [available(id)[0],extra]){
          start(a,1);const r=current();
          if(a.source){r.help=2;r.open=true;r.error=true;r.answers[0]=a.inputs[0].options?.[0][0]||'2/';continue}
          r.answers=a.inputs.map(f=>String(f.expected));
          main.querySelector('form').requestSubmit();
        }
      }
      start(reserve('5.2.formal'),2);
      current().help=3;
      start(reserve('5.4.growth'),2);
      current().calc=['2','1/2'];current().selected={A:'0-1'};
      state.paths.same.draft[0]='3/';
      state.labs['1.2'].prediction='7';
      state.perspective['5.4'].answers=['10000','4','73,2'];
      state.lang='en';state.large=true;save();
      return [validate(structuredClone(state)),events()];
    }""")
    old.close()
    assert saved['version'] == 6 and len(saved['records']) == 12 and len(events) == 5
    page.reload()
    assert page.evaluate('state') == {**saved, 'version': 7, 'world': page.evaluate('newWorld()')}
    assert page.evaluate('events()') == events
    print('PASS authentic main v6 → v7, 5 events, 7 reserve drafts, settings, labs and pending route')


def geometry(js):
    assert js("""()=>{
      let charts=0,points=0;
      const eq=(x,y)=>Math.abs(x-y)<1e-7;
      for(const f of families.filter(f=>f.skill==='6.4')){
        for(let n=0;n<12;n++){
          const a=instance(f,n),[x,y]=a.content;
          for(const step of [2,3]){
            const div=document.createElement('div');div.innerHTML=a.graphPair({step,selected:{}});
            const plots=div.querySelectorAll('[data-chart] > svg');
            if(plots.length!==2)throw Error('pair');
            for(const plot of plots){
              charts++;
              const [yl,xl]=[...plot.querySelectorAll(':scope > text')].map(e=>e.textContent);
              const X=xl.includes('log₁₀'),Y=yl.includes('log₁₀');
              if((a.sonic&&Y)||(!a.sonic&&X)||!xl.includes(a.xLabel())||!yl.includes(a.yLabel()))throw Error('axes');
              const ticks=[...plot.querySelectorAll('text[text-anchor=end]')].map(el=>Number(el.textContent.replace(',','.')));
              const scale=(v,l,h,log)=>log?Math.log(v/l)/Math.log(h/l):(v-l)/(h-l);
              const nodes=plot.querySelectorAll('[data-point]');
              if(nodes.length!==x.length-(step===2))throw Error(['points',a.kind,n,step,nodes.length,x.length,xl,yl]);
              for(const point of nodes){
                const i=+point.dataset.key.slice(2);
                if(step===2&&i===a.gap)throw Error('gap shown');
                const cx=394*scale(x[i],X?1e-13:0,x.at(-1),X);
                const cy=176*(1-scale(y[i],ticks[0],ticks.at(-1),Y));
                if(!eq(+point.getAttribute('cx'),cx)||!eq(+point.getAttribute('cy'),cy))throw Error([a.kind,n,i]);
                points++;
              }
            }
          }
        }
      }
      return charts===240&&points>1200;
    }""")
    print('PASS 240 SVGs, actual coordinates, unrounded data, gaps and log x vs log y')


def layouts(page):
    js = page.evaluate
    for w, h in [(1280, 800), (1366, 768)]:
        page.set_viewport_size(dict(width=w, height=h))
        assert js("""()=>{
          state=fresh();
          for(const lang of ['es','en'])for(const large of [false,true]){
            state.lang=lang;state.large=large;
            for(const f of families.filter(f=>f.skill[0]==='6')){
              state.records=[];
              const a=instance(f,2);start(a,2);
              for(let step=0;step<=a.steps.length;step++){
                const r=current();r.step=step;r.help=3;r.open=true;
                if(r.reflection&&step===4)r.reflection.seen=true;
                render();
                if(document.documentElement.scrollWidth>innerWidth||main.innerText.includes('undefined'))
                  throw Error([a.id,step,lang,large,main.scrollWidth]);
                for(const table of main.querySelectorAll('table')){
                  if(table.getBoundingClientRect().right>innerWidth)throw Error(a.id);
                }
                for(const svg of main.querySelectorAll('.chart > svg')){
                  const frame=svg.getBoundingClientRect(),labels=[...svg.querySelectorAll('text')].map(e=>e.getBoundingClientRect());
                  if(frame.width<450||frame.height<220)throw Error('small '+a.id);
                  labels.forEach((rect,i)=>{
                    if(rect.left<frame.left-1||rect.right>frame.right+1||labels.slice(i+1).some(b=>
                      Math.min(rect.right,b.right)>Math.max(rect.left,b.left)+1&&Math.min(rect.bottom,b.bottom)>Math.max(rect.top,b.top)+1))
                        throw Error([a.id,lang,step,i,svg.getAttribute('aria-label')]);
                  });
                }
              }
            }
          }
          const l=hex=>[1,3,5].reduce((s,i,j)=>{
            const x=parseInt(hex.slice(i,i+2),16)/255;
            return s+[.2126,.7152,.0722][j]*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4);
          },.05);
          return [['#ffffff','#6741b5'],['#ffffff','#655b78'],['#eee5ff','#30234c'],['#d9f7ec','#30234c'],
            ['#ffffff','#823237']].every(([bg,fg])=>l(bg)/l(fg)>=4.5);
        }""")
        print('PASS 38 activity/phase views × ES/EN × normal/large, SVG labels and contrast', w, h)


def interactions(page, answers):
    js, loc = page.evaluate, page.locator
    page.set_viewport_size(dict(width=1280, height=800))

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=args.screens/(name+'.png'), full_page=True)

    def start(kind, n=0, stage=1):
        js("""([k,n,s])=>start(available(k==='cooling'?'6.3':families.find(f=>f.id==='world.'+k).skill)
          .find(a=>a.kind===k&&a.params===n),s)""", [kind,n,stage])

    def fill():
        values = answers[js('current().key')]
        for el in loc('form [data-field]:enabled').all():
            i = int(el.get_attribute('data-field'))
            if el.evaluate("e=>e.tagName==='SELECT'"):
                el.select_option(values[i])
            else:
                value = values[i]
                if '.' in value and 'e' not in value:
                    value = (format(float(value), '.4g') if abs(float(value)) < 1 else str(round(float(value), 3))).replace('.', ',')
                el.fill(value)

    def submit():
        loc('form button.primary').first.click()

    def reload_saved():
        snapshot = js('state')
        page.reload()
        assert js('state') == snapshot and not js('issue')

    def switch():
        before = js('state')
        click('language')
        assert js('state') == {**before, 'lang': 'en' if before['lang'] == 'es' else 'es'}

    js("state=fresh();go('home')")
    click('space/6')
    shot('01-espacio')
    click('worldLab/6.1')
    assert not loc('[data-rule]').count()
    submit()
    assert not loc('[data-rule]').count()
    loc('[data-prediction]').fill('3')
    submit()
    loc('[data-trial=a]').select_option('10')
    assert not loc('[data-rule]').count()
    loc('[data-prediction]').fill('3,01')
    submit()
    loc('[data-rule][value=same]').check()
    reload_saved()
    shot('02-sonido')
    click('skill/6.1')
    loc('#variant').select_option('6.1.double')
    click('begin/6.1/0')
    loc('[data-field="0"]').focus()
    page.keyboard.press('Tab')
    assert js("document.activeElement.dataset.field==='1'&&getComputedStyle(document.activeElement).outlineStyle==='solid'")
    fill()
    loc('[data-field="0"]').fill('80')
    submit()
    assert js('current().error') and 'factor' in loc('#msg0').inner_text()
    shot('03-error-duplicacion')
    fill()
    submit()
    assert not js('events().at(-1).independent')
    shot('04-duplicacion')
    click('next')
    click('help')
    fill()
    submit()
    assert js('events().at(-1).independent')
    start('intensity', 1)
    fill()
    loc('[data-field="1"]').fill('1e-')
    submit()
    assert not js('current().error')
    loc('[data-field="1"]').fill('1e-12')
    submit()
    assert js('current().error')
    click('help')
    click('help')
    click('help')
    old = js('current().key')
    click('next')
    assert js('current().key') != old
    start('interest', stage=0)
    fill()
    loc('[data-field="4"]').fill('10')
    submit()
    assert 'umbral' in loc('#msg4').inner_text()
    shot('05-interes')
    fill()
    submit()
    shot('06-periodos')
    start('algae', 2, 2)
    switch()
    shot('07-transfer-en')
    switch()
    start('loss')
    fill()
    loc('[data-field="0"]').fill('0.75')
    submit()
    assert '100 %' in loc('#msg0').inner_text()
    shot('08-perdida')
    click('space/6')
    click('worldLab/6.3')
    for hours, value in [(4,'50'),(8,'25'),(12,'12,5'),(6,'35,36')]:
        loc('[data-trial=b]').select_option(str(hours))
        assert not loc('main .chart').count()
        loc('[data-prediction]').fill(value)
        submit()
        assert value+' %' in loc('main [role=status]').inner_text()
    loc('[data-rule][value=same]').check()
    shot('09-vida-media')
    reload_saved()
    start('cooling', 2, 2)
    fill()
    submit()
    shot('10-enfriamiento')
    assert js("progress(skills['6.3']).level===1&&events().at(-1).extra")
    click('space/6')
    click('skill/6.4')
    assert loc('#variant option').count() == 6
    loc('#variant').select_option('6.4.video')
    shot('11-expedientes')
    print('PASS labs, threshold errors, doubling, help, format, keyboard, Extra')
    for idx, kind in enumerate(['cases','video','decay','micro','sound']):
        page.set_viewport_size(dict(width=1366, height=768))
        click('skill/6.4') if loc('[data-action="skill/6.4"]').count() else js("go('skill/6.4')")
        loc('#variant').select_option('6.4.'+kind)
        click('begin/6.4/1')
        if idx == 0:
            shot('12-casos')
            click('help')
            click('help')
            click('toggle')
        for step in range(4):
            assert js('current().step') == step and not js('current().order')
            assert not loc('#draft6').count()
            assert not js("main.innerText.includes(bank.get(current().key).model())")
            if step == 1:
                assert loc('table [data-field]').count() == 3
                loc('table [data-field]').first.fill('1,')
                if idx == 1:
                    switch()
                    reload_saved()
                    shot('13-tabla-recuperada-en')
                    switch()
            if step == 2:
                svg = loc('[data-place]')
                values = answers[js('current().key')]
                pos = svg.evaluate("""(svg,v)=>{
                  const {direction,size,fixed}=svg.dataset;
                  const point=direction==='x'?new DOMPoint(size*v/100,+fixed):new DOMPoint(+fixed,size*(1-v/100));
                  const p=point.matrixTransform(svg.getScreenCTM());return [p.x,p.y];
                }""", float(values[5]))
                page.mouse.click(*pos)
                assert js("reviewResults(bank.get(current().key),current())[5]==='ok'")
                loc('[data-point]').first.focus()
                page.keyboard.press('Enter')
                assert js("Object.keys(current().selected).length===1")
                reload_saved()
                if idx == 4:
                    shot('18-eje-sonido')
                if idx == 2:
                    shot('16-desintegracion')
            fill()
            if step == 3 and idx == 1:
                shot('14-analisis-video')
            if step == 3 and idx == 3:
                shot('17-recuentos')
            submit()
            reload_saved()
        assert js('current().step===4')
        submit()
        assert not js('current().reflection.seen')
        draft = ['El intervalo de 2 a 4 días dura el doble que el primero.',
                 'Hasta la hora 3 las vistas se multiplican por 5 cada hora. Después crecen más despacio en términos relativos.',
                 'La masa se reduce a la mitad cada cuatro años.',
                 'El primer recuento se duplica en una hora.',
                 'Con el mismo factor de intensidad, el incremento de nivel se mantiene.'][idx]
        loc('#draft6').fill(draft)
        if idx == 1:
            shot('15-borrador')
        switch()
        assert loc('#draft6').input_value() == draft
        switch()
        submit()
        assert js('current().reflection.seen&&!current().order')
        loc('[data-review="0"]').check()
        reload_saved()
        loc('#draft6').fill(draft+' '+['Compararía factores diarios.', 'La pendiente cambia en la gráfica semilogarítmica.',
                              'La pendiente semilogarítmica es constante.', 'El factor se mantiene en esta serie.', 'La referencia debe permanecer fija.'][idx])
        if idx == 1:
            shot('19-autorrevision')
        if idx == 3:
            switch()
            shot('21-review-en')
            switch()
        for i in [1,2,3]:
            loc(f'[data-review="{i}"]').check()
        submit()
        assert js('!!current().order')
        assert js("progress(skills['6.4']).level") == min(idx+1, 3)
        reload_saved()
        if idx in [1,2]:
            click('skill/6.4')
            shot('20-autonomia' if idx == 1 else '22-consolidacion')
    print('PASS five cases × five stages, drafts, prediction, graph mouse/keyboard, reload, language and self-review')
    start('sound', 1)
    fill()
    submit()
    loc('[data-field="2"]').fill('6')
    click('help')
    click('help')
    before = js('state')
    click('save')
    with page.expect_download() as download:
        click('export')
    data = json.loads(download.value.path().read_text())
    assert data == js('state')
    for error in ('selected','step','version','reflection','world','order','source'):
        bad = json.loads(json.dumps(before))
        record = bad['records'][-1]
        if error == 'selected':
            record['selected'] = {'A':'0-9'}
        elif error == 'step':
            record['step'] = 4
        elif error == 'version':
            bad['version'] = 6
        elif error == 'reflection':
            record['reflection']['seen'] = True
        elif error == 'world':
            bad['world']['6.3']['a'] = 0
        elif error == 'order':
            record['order'] = 100
        else:
            record['source'] = ['world.sound', 3]
        js("document.querySelector('#importStatus').textContent=''")
        loc('#file').set_input_files(dict(name='bad.json',mimeType='application/json',buffer=json.dumps(bad).encode()))
        page.wait_for_function("document.querySelector('#importStatus').textContent.includes('inválido')")
        assert js('state') == data
    js("state=fresh();go('save')")
    loc('#file').set_input_files(dict(name='ok.json',mimeType='application/json',buffer=json.dumps(data).encode()))
    click('confirm')
    assert js('state') == data
    click('home')
    click('continue')
    assert js('state') == before
    reload_saved()
    shot('23-reanudacion')
    print('PASS export, 7 rejected imports without loss, restore and resume')


with sync_playwright() as pw:
    path = pw.chromium.executable_path
    browser = pw.chromium.launch(executable_path=path if Path(path).exists() else shutil.which('chromium'))
    print(browser.version)
    context = browser.new_context(offline=True)
    external, errors = [], []
    context.on('request', lambda req: external.append(req.url) if req.url != url else None)
    context.route('**/*', lambda route: route.fulfill(path=root/'logaritmosMYP5.html', content_type='text/html; charset=utf-8')
                  if route.request.url == url else route.abort())
    page = context.new_page()
    page.set_default_timeout(4000)
    page.on('pageerror', lambda error: errors.append(error.stack))
    page.goto(url)
    migration(context, page)
    page.evaluate("state=fresh();go('home')")
    answers = catalogue(page.evaluate)
    diagnostics(page.evaluate)
    geometry(page.evaluate)
    progression(page.evaluate, answers)
    layouts(page)
    interactions(page, answers)
    assert not external and not errors, (external, errors)
    print('PASS offline, no page errors or external requests')
    browser.close()
