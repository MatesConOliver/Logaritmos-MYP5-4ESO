"""Offline Playwright check of the reward UI with a synthetic ID, never a live account."""
import argparse
from pathlib import Path
import re
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument('--engine', choices=['chromium', 'webkit'], required=True)
args = parser.parse_args()
app = Path(__file__).resolve().parents[1] / 'logaritmosMYP5.html'
url = 'https://offline.test/logaritmosMYP5.html'
public_id = 'stu_Sample-02'
with sync_playwright() as pw:
    browser = getattr(pw, args.engine).launch()
    context = browser.new_context(offline=True, viewport={'width': 1280, 'height': 800})
    errors = []

    def serve(route):
        if route.request.url == url:
            route.fulfill(path=app, content_type='text/html')
        else:
            errors.append(route.request.url)
            route.abort()

    context.route('**/*', serve)
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(url)
    loc = page.locator

    def click(action):
        loc(f'[data-action="{action}"]').first.click()

    click('progress')
    assert loc('.badgeReward').count() == 13
    assert not loc('[data-action^="reward/"]').count()
    click('home')
    click('continue')
    loc('input[data-field="0"]').fill('3')
    loc('form button[type=submit]').click()
    click('progress')
    assert loc('[data-action^="reward/"]').count() == 1
    click('reward/eff_first')
    field = loc('#rewardId')
    assert field.evaluate('el => el === document.activeElement')
    field.fill('Not an ID')
    field.press('Enter')
    assert loc('#rewardError').inner_text()
    field.fill(public_id)
    field.press('Enter')
    code = loc('#rewardValue').input_value()
    assert re.fullmatch(r'[A-Z0-9]{4}(?:-[A-Z0-9]{4}){6}', code)
    assert loc('#rewardValue').evaluate('el=>el.scrollWidth<=el.clientWidth+1')
    click('copyReward')
    loc('#rewardStatus').wait_for(state='visible')
    assert 'copiado' in loc('#rewardStatus').inner_text() or loc('#rewardValue').evaluate(
        'el=>el.selectionStart===0 && el.selectionEnd===el.value.length')
    page.keyboard.press('Escape')
    assert loc('[data-action="reward/eff_first"]').evaluate('el=>el===document.activeElement')
    click('language')
    click('reward/eff_first')
    assert loc('#rewardValue').input_value() == code
    click('closeReward')
    saved = page.evaluate('localStorage.getItem(STORAGE)')
    assert public_id not in saved and code not in saved
    page.reload()
    click('reward/eff_first')
    assert loc('#rewardId').input_value() == ''
    assert not errors, errors
    print('PASS', args.engine, 'offline rewards, eligibility, focus, copy, language and reload')
    browser.close()
