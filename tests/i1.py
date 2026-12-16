"""Run python3 tests/i1.py [--webkit] [--file] [--screens DIR] with Playwright.
The default mode serves the unchanged HTML from memory with networking offline.
"""
import argparse
import json
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright

html = Path(__file__).resolve().parents[1] / 'logaritmosMYP5.html'
parser = argparse.ArgumentParser()
parser.add_argument('--webkit', action='store_true')
parser.add_argument('--file', action='store_true')
parser.add_argument('--screens', type=Path)
args = parser.parse_args()
url = html.as_uri() if args.file else 'https://offline.test/logaritmosMYP5.html'


def run(browser):
    context = browser.new_context(viewport={'width': 1366, 'height': 768}, offline=True)
    external, errors = [], []

    def intercept(route):
        if route.request.url == url:
            route.fulfill(path=html, content_type='text/html; charset=utf-8')
        else:
            external.append(route.request.url)
            route.abort()

    if not args.file:
        context.route('**/*', intercept)
    context.on('request', lambda req: external.append(req.url) if req.url != url else None)
    page = context.new_page()
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.set_default_timeout(3500)
    page.goto(url)
    js, loc = page.evaluate, page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    def shot(name):
        if args.screens:
            args.screens.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=args.screens / (name + '.png'), full_page=True)

    def verify(case, expression):
        assert js(expression), case
        assert not errors, errors
        print('PASS', case)

    shot('inicio')
    verify('catalogue', """all.length===24 && core.length===23 && skills['4.3'].tags==='X'
       && spaces.map((_,i)=>bySpace(i+1,core).length).join()==='4,4,4,3,4,4'
       && all.every(s=>s.id==='6.4'||s.required.length>0)""")
    for n in range(1, 7):
        click(f'space/{n}')
        if n == 1:
            shot('espacio')
        assert loc('.skill').count() == 4
        for k in range(1, 5):
            click(f'skill/{n}.{k}')
            assert loc('h1').inner_text().startswith(f'{n}.{k}')
            if n in (3, 4, 5, 6):
                assert loc('#variant').is_visible()
            if n > 5:
                assert loc('[data-action^="begin/"]').count() == 3 and 'Pendiente de implementación' not in loc('main').inner_text()
            click(f'space/{n}')
        click('home')
    for section in ['exam', 'progress', 'tools']:
        click(section)
    loc('[data-point="0"]').focus()
    page.keyboard.press('Enter')
    assert '0,1' in loc('#point').inner_text()
    loc('[data-point="2"]').click()
    assert '10' in loc('#point').inner_text()
    verify('SVG coordinates and non-positive log rejection', """(()=>{
       const x={min:0,max:10,label:'t',ticks:[]},y={min:.1,max:10,label:'g',ticks:[],log:true};
       const svg=plot([[2,1]],x,y);
       try{plot([[0,0]],x,y);return false}catch(e){return e instanceof RangeError&&svg.includes('cx="80" cy="80"')}
    })()""")
    click('settings')
    loc('#large').check()
    click('home')
    page.set_viewport_size({'width': 1280, 'height': 800})
    verify('desktop layout', 'document.documentElement.scrollWidth<=1280')
    click('settings')
    loc('#large').uncheck()
    click('home')
    page.keyboard.press('Tab')
    assert js("document.activeElement.matches('button:focus-visible') && getComputedStyle(document.activeElement).outlineStyle!=='none'")
    click('continue')
    shot('aprender')
    text = loc('input[type=text]')
    submit = loc('button[type=submit]')
    text.fill('1/0')
    text.press('Enter')
    verify('invalid input', "current().checked&&!current().error&&!current().order")
    click('help')
    click('toggle')
    text.fill('6/2')
    click('language')
    page.reload()
    verify('reload and language', """state.lang==='en' && current().answers[0]==='6/2' &&
        current().help===1&&!current().open&&document.documentElement.lang==='en'""")
    text.press('Enter')
    verify('general help, equivalent answer, award', """events().length===1 && events()[0].independent &&
        awards(events()).length===1&&progress(skills['1.1']).level===1""")
    click('next')
    assert js('current().stage===1')
    text.fill('4')
    submit.click()
    click('home')
    click('continue')
    page.reload()
    assert js('current().error')
    text.fill('5')
    submit.click()
    verify('error then correction', '!events()[1].independent')
    click('next')
    assert js('current().stage===2')
    click('help')
    click('help')
    click('toggle')
    page.reload()
    text.fill('3')
    submit.click()
    verify('specific help survives closing', '!events()[2].independent && current().help===2')
    click('home')
    click('space/2')
    click('skill/2.1')
    loc('#variant').select_option('2.1.fraction')
    click('begin/2.1/1')
    click('language')
    shot('practica')
    verify('MathML', """document.querySelector('.problem msub').getBoundingClientRect().height>25 &&
        [...document.querySelectorAll('math')].every(m=>m.getBoundingClientRect().width>0)""")
    text.fill('0,5')
    loc('[value=direct]').check()
    before = js('JSON.stringify(current())')
    click('language')
    assert before == js('JSON.stringify(current())')
    submit.click()
    verify('structured answer', "events()[3].independent && events()[3].variants.join()==='2.1.fraction'")
    click('next')
    text.fill('0.25')
    loc('[value=reverse]').check()
    submit.click()
    verify('wrong verification', 'current().error&&!current().order')
    for _ in range(3):
        click('help')
    old = js('current().key')
    click('next')
    assert js('current().key') != old
    text.fill('2/6')
    loc('[value=direct]').check()
    click('language')
    shot('desafio')
    click('save')
    with page.expect_download() as download:
        click('export')
    data = json.loads(download.value.path().read_text())
    assert data == js('state')
    assert js("awards(events())[0].id.startsWith('levelup.logs.eff_first:')")
    click('home')
    click('continue')
    submit.click()
    click('save')
    original = js('state')

    def upload(raw):
        loc('#file').set_input_files({'name': 'progress.json', 'mimeType': 'application/json', 'buffer': raw.encode()})

    for raw in ['{', '{}', json.dumps(dict(data, version=99)), json.dumps(dict(data, route='work/unknown')),
                json.dumps(dict(data, records=data['records'] * 2)),
                json.dumps(dict(data, records=[dict(data['records'][0], answers=['wrong'])])),
                json.dumps(dict(data, records=[dict(data['records'][0], help=4)]))]:
        js("document.querySelector('#importStatus').textContent=''")
        upload(raw)
        loc('#importStatus').get_by_text('inválido', exact=False).wait_for()
        assert js('state') == original
    upload(json.dumps(data))
    click('cancel')
    assert js('state') == original
    upload(json.dumps(data))
    click('confirm')
    page.reload()
    assert js('state') == data
    print('PASS JSON export, invalid imports, cancel and restore')
    click('home')
    click('continue')
    assert text.input_value() == '2/6'
    assert loc('[value=direct]').is_checked()
    submit.click()
    click('progress')
    click('skill/2.1')
    loc('[data-action^="work/"]').first.click()
    verify('review cannot earn again', "current().order && events().length===5 && progress(skills['2.1']).level===1")
    verify('rational checks and precision', """(()=>{
      const f={type:'number',expected:'1/2'};
      return ['−1/-2','0,5','.5','+4 / 8'].every(v=>checkField(f,v)==='ok')
        && ['','Infinity','1/0','1.2,3','3abc','1e400','0.5.0'].every(v=>checkField(f,v)==='invalid')
        && checkField(f,'0.5000000000000000000000001')!=='ok'
        && checkField({...f,form:'fraction'},'.5')==='form'
        && checkField({...f,domain:v=>v.n>0n},'-1')==='domain'
        && checkField({expected:3.3581,digits:3},'3,358')==='ok'
        && checkField({expected:3.3581,digits:3},'3.359')!=='ok'
        && checkField({...f,type:'quantity',unit:'g'},'0.5')==='unit'
        && identity('x',['0.5',2])===identity('x',['2/4','4/2']);
    })()""")
    verify('demo oracle', """[...available('1.1').slice(0,4),...available('2.1').filter(a=>a.id==='log.simpleRoot'&&!a.source)].every((a,i)=>{
       const expected=['3','5','3','4','1/2','1/4','1/3','1/2'][i];
       const [b,x]=a.params;
       return Math.abs(Math.pow(b,rational(expected).value)-x)<1e-12
          && correct(assess(a,[expected,'direct']))&&!correct(assess(a,['0','direct']));
    })""")
    verify('deduplication, delayed consolidation, extra and 6.4', """(()=>{
       const e=(key,variants,independent=true,extra=false)=>({key,variants,independent,extra,complete:true});
       const req=['a','b','c','d','e'], list=req.map(v=>e(v,[v]));
       const test=rows=>mastery(req,rows).level;
       const cases=rows=>mastery([],rows,false,true).level;
       const partial=e('1',req,false), multi=e('2',req), duplicate=e('2',req), more=e('3',req);
       const extra=e('x',req,true,true);
       return test([multi,duplicate])===1&&test([multi,extra])===1&&test([multi,more])===2
          && test([...list.slice(0,4),extra])===1&&test(list)===2&&test([...list,partial])===2
          && test([...list,more,partial])===3&&mastery(req,[extra],true).independent===1
          && test([partial,e('1',req),multi])===1&&cases([partial,partial])===1
          && cases([partial,multi])===2&&cases([partial,multi,more])===3;
    })()""")
    second = context.new_page()
    second.goto(url)
    second.locator('[data-action=home]').first.click()
    saved = second.evaluate('localStorage.getItem(STORAGE)')
    click('progress')
    assert js('localStorage.getItem(STORAGE)') == saved
    verify('tab conflict', "issue==='conflict'")
    second.close()
    js("localStorage.setItem(STORAGE,'bad')")
    page.reload()
    click('save')
    verify('corrupt save preserved', "issue==='corrupt'&&localStorage.getItem(STORAGE)==='bad'")
    js("localStorage.clear()")
    page.reload()
    js("() => {Storage.prototype.setItem=()=>{throw new DOMException('quota','QuotaExceededError')}}")
    click('continue')
    verify('storage failure warning', "issue==='storage'&&!!document.querySelector('#warning').textContent")
    assert not external, external
    print('PASS offline, no external requests')
    context.close()


with sync_playwright() as pw:
    engine = pw.webkit if args.webkit else pw.chromium
    options = {} if args.webkit or Path(engine.executable_path).exists() else {'executable_path': shutil.which('chromium')}
    browser = engine.launch(**options)
    print(engine.name, browser.version)
    run(browser)
    browser.close()
