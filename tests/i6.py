"""Offline DOM checks. Run python tests/i6.py [--engine chromium|webkit] [--screens DIR]."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = 'https://offline.test/logaritmosMYP5.html'
parser = argparse.ArgumentParser()
parser.add_argument('--engine', choices=['chromium', 'webkit'])
parser.add_argument('--screens', type=Path)
args = parser.parse_args()


def run(engine):
    browser = engine.launch()
    context = browser.new_context(offline=True, viewport={'width': 1366, 'height': 768})
    errors, unexpected = [], []

    def serve(route):
        if route.request.url == url:
            route.fulfill(path=root / 'logaritmosMYP5.html', content_type='text/html')
        else:
            unexpected.append(route.request.url)
            route.abort()

    context.route('**/*', serve)
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    loc = page.locator

    def click(action):
        buttons = loc(f'[data-action="{action}"]')
        (buttons.first if action in ('home', 'exam') else buttons).click()

    def screen(name):
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if args.screens:
            args.screens.mkdir(exist_ok=True, parents=True)
            page.screenshot(full_page=True, path=args.screens / f'{engine.name}-{name}.png')

    click('tools')
    loc('#calcA').fill('8')
    loc('#calcB').fill('2')
    click('calc/3')
    assert loc('#calculation').inner_text() == '3'
    screen('calculadora')
    click('exam')
    loc('#scope6').select_option('plus')
    loc('#count6').select_option('10')
    loc('#extra6').check()
    for _ in range(2):
        click('language')
        assert loc('#scope6').input_value() == 'plus'
        assert loc('#count6').input_value() == '10' and loc('#extra6').is_checked()
    screen('preparacion')
    click('newMock')
    for i in range(15):
        click(f'question/{i}')
        assert loc('[aria-current=step]').get_attribute('data-action') == f'question/{i}'
        assert not loc('[data-action=help], [data-action=tools], #calcA, [aria-invalid], .good').count()
        assert loc('[data-paper]').count() > 0
        if i in (0, 6, 11, 13, 14):
            screen(f'pregunta-{i}')
    click('question/0')
    loc('input[value=power]').check()
    loc('[data-paper="1"]').fill('4/')
    click('question/14')
    loc('[data-paper="0"]').fill('3,01')
    loc('[data-paper="4"]').fill('Dos escalas distintas')
    click('language')
    page.reload()
    assert loc('html').get_attribute('lang') == 'en'
    assert loc('[data-paper="0"]').input_value() == '3,01'
    assert loc('[data-paper="4"]').input_value() == 'Dos escalas distintas'
    click('exam')
    click('home')
    click('mock')
    click('question/0')
    assert loc('[data-paper="1"]').input_value() == '4/'
    assert loc('input[value=power]').is_checked()
    click('submitMock')
    click('cancel')
    click('submitMock')
    click('seal')
    assert loc('main h1').inner_text() == '0.75 / 10'
    screen('informe')
    loc('#reviewNote').fill('Review')
    loc('#selfCheck').check()
    page.reload()
    assert loc('#reviewNote').input_value() == 'Review' and loc('#selfCheck').is_checked()
    assert loc('main h1').inner_text() == '0.75 / 10'
    click('exam')
    click('startReview')
    click('help')
    click('help')
    click('exam')
    page.reload()
    click('resumeRun')
    assert page.evaluate('current().help === 2')
    key = page.evaluate('current().key')
    click('help')
    screen('repaso-solucion')
    click('similar')
    assert page.evaluate('key=>current().key!==key&&record(key).help===3&&current().help===0', key)
    assert page.evaluate('state.prep.run.keys.length===1')
    click('finishRun')
    loc('#extra6').check()
    click('startGlobal')
    assert page.evaluate('state.prep.run.plan.length === 7')
    click('finishRun')
    click('progress')
    assert loc('.badges6 > div').count() == 10
    page.set_viewport_size({'width': 1280, 'height': 800})
    screen('progreso')
    click('save')
    with page.expect_download() as save:
        click('export')
    loc('#file').set_input_files(save.value.path())
    click('cancel')
    loc('#file').set_input_files(save.value.path())
    click('confirm')
    assert page.evaluate('state.prep.history.length === 1 && !issue')
    page.keyboard.press('Tab')
    assert page.evaluate('document.activeElement.matches(":focus-visible")')
    assert not errors and not unexpected, (errors, unexpected)
    print('PASS', engine.name, browser.version, 'I6 + F2 offline DOM')
    browser.close()


with sync_playwright() as pw:
    for name in [args.engine] if args.engine else ['chromium', 'webkit']:
        run(getattr(pw, name))
