"""Cross-check the distributed application without a browser. Python 3.11+, lxml, Node 20+."""
import ast
from collections import Counter
import decimal
from fractions import Fraction
import json
from pathlib import Path
import re
import subprocess
from lxml import html

root = Path(__file__).resolve().parent
decimal.getcontext().prec = 50


def definitions(name):
    # Reuse the repository's mathematical oracles, skipping CLI and browser startup.
    path = root / (name + '.py')
    tree = ast.parse(path.read_text())
    tree.body = [s for s in tree.body if isinstance(s, (ast.Import, ast.ImportFrom, ast.FunctionDef))
                 and not getattr(s, 'module', '').startswith('playwright')]
    ns = {}
    exec(compile(tree, str(path), 'exec'), ns)
    return ns


oracle = [definitions(n) for n in ('i2a', 'i2b', 'i3a', 'i3b', 'i4', 'i5')]


def translate(el):
    return [float(x) for x in el.get('transform')[10:-1].split()]


def solve(r):
    n = int(r['skill'][0])
    funcs = oracle[n-1]
    kind = r['variant'][4:]
    if n == 1:
        return funcs['oracle']([r['skill'], r['variant'], r['params'], r['captions']])
    if n == 2:
        return funcs['oracle']([r['skill'], kind, r['params'], r['prompt']])
    if n == 3:
        transfer = re.search('<math>.*?</math>', r['fields'], re.S)
        return funcs['oracle'](kind, r['prompt'], transfer[0] if transfer else '')
    if n == 4:
        raw = r['prompt'] + '<small>' + r['instruction'] + '</small>' + r['fields']
        maths = re.findall('<math>.*?</math>', raw, re.S)
        return funcs['solve']([kind, maths[0], maths[1:], html.fromstring('<div>'+raw+'</div>').text_content()])
    tree = html.fragment_fromstring(r['graph'], create_parent='div')
    svg = tree.xpath('//*[@data-place]')
    if svg:
        r['target'] = svg[0].xpath('ancestor::*[@data-chart][1]/@data-chart')[0]
    if n == 5:
        r.update(table=[[c.text_content() for c in row.xpath('./td')] for row in tree.xpath('//tr')],
                 fticks=[[c.text_content(), float(c.get('x'))] for c in tree.xpath('//text[@y="380"]')],
                 formula=re.findall('<(msup|msub)>', r['prompt']), leaks=bool(tree.xpath('//circle[@aria-label]')),
                 refLabel=bool(tree.xpath('//*[@class="reference"][@aria-label or @data-point]')),
                 ticks=tree.xpath('//*[@data-chart="scale"]//text[@y="58"]/text()'), marks={}, axes={}, refs={})
        for chart in tree.xpath('//*[@data-chart]'):
            name = chart.get('data-chart')
            r['marks'][name] = [[float(el.get(a)) for a in ('cx','cy')] for el in chart.xpath('.//circle')]
            if r['skill']=='5.4':
                r['axes'][name] = dict(title=chart.xpath('.//text[@y="-14"]/text()')[0],
                                       ticks=chart.xpath('.//text[@x="-14"]/text()'))
                ref = chart.xpath('.//*[@class="reference"]')
                if ref:
                    r['refs'][name] = translate(ref[0])
        if kind == 'graph':
            path = tree.xpath('//svg//svg//path/@d')[0]
            r['left'] = float(re.search(r'M\s*([-+.0-9eE]+)', path)[1])
    elif r['skill'] == '6.4':
        log = tree.xpath('//svg[contains(@aria-label,"log₁₀")]')[0]
        r['letter'] = log.getparent().get('data-chart')
        x, y = translate(log.xpath('.//*[@class="reading6"]')[0])
        r['fraction'] = x/394 if kind == 'sound' else 1-y/176
        r['linearMax'] = None if 'log₁₀' in svg[0].get('aria-label') else (
            1e-8 if kind == 'sound' else float(svg[0].xpath('.//text[@text-anchor="end"]/text()')[-1]))
    return funcs['solve'](r)


if __name__ == '__main__':
    rows = json.loads(subprocess.check_output(['node',root/'f1.cjs','catalogue']))
    print('Initial / reserve', Counter((r['skill'][0],r['initial']) for r in rows), flush=True)
    print('Families', len(set(r['id'] for r in rows)), 'tasks', len(rows), flush=True)
    answers = {}
    for r in rows:
        try:
            values = solve(r)
            assert r['key'] not in answers
            answers[r['key']] = [str(float(v)) if r['skill'][0]=='6' and isinstance(v,Fraction)
                                 else str(v) for v in values]
        except Exception:
            print(r['key'], r['prompt'][:200])
            raise
    subprocess.run(['node',root/'f1.cjs'],input=json.dumps(answers).encode(),check=True)

    views = subprocess.check_output(['node',root/'f1.cjs','views']).splitlines()
    pending = {(lang,r['key']) for r in rows if r['initial'] for lang in ('es','en')}
    for line in views:
        lang, key, markup = json.loads(line)
        pending.remove((lang,key))
        dom = html.fragment_fromstring(markup,create_parent='div')
        ids = dom.xpath('//@id')
        assert len(set(ids)) == len(ids), key
        for item in dom.xpath('//@aria-describedby|//@aria-labelledby'):
            assert all(ref in ids for ref in item.split()), (key,item)
        for field in dom.xpath('//input|//select|//textarea'):
            assert (field.xpath('ancestor::label') or field.get('aria-label') or field.get('aria-labelledby')
                    or field.get('id') and dom.xpath('//label[@for=$id]',id=field.get('id'))), (key,field.attrib)
        assert not re.search(r'undefined|NaN|Infinity|\[object Object\]',markup), key
    assert not pending
    print('PASS initial fragments ES+EN, labels, ID references and unique IDs',len(views))

    def luminance(code):
        channels = [v / 255 for v in bytes.fromhex(code)]
        linear = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in channels]
        return sum(c*w for c,w in zip(linear,(.2126,.7152,.0722)))

    css = (root.parent/'logaritmosMYP5.html').read_text().split('</style>')[0]
    for color in ('30234c','655b78','6741b5','15806b','a798c8','817099'):
        if '#'+color in css:
            print('Contrast #' + color, 'on white', round(1.05 / (.05+luminance(color)),2))
