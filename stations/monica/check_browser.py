"""Exercise a clean local instance, including the original Vue note and delete dialog."""
import os
import secrets
import subprocess as sp
import time
import urllib.request as http
from pathlib import Path

from playwright.sync_api import sync_playwright
from oci import images, ROOT


def compose(*args):
    sp.run(['docker', 'compose', '-f', str(ROOT / 'stations/monica/compose.yml'), *args], check=True)


def up():
    compose('up', '-d')
    for _ in range(150):
        try:
            with http.urlopen(URL + '/login', timeout=4) as page:
                if b'name="password"' in page.read():
                    return
        except OSError:
            pass
        time.sleep(2)
    raise RuntimeError('No Monica login page after 300 seconds')


def notes(page):
    page.get_by_text('Notes, reminders', exact=False).first.click()
    return page.locator('.notes textarea').first


def check(page):
    password = secrets.token_urlsafe(24) + '9A!z'
    email = 'demo@example.org'
    page.goto(URL + '/register?lang=en')
    for key, value in dict(email=email, first_name='River', last_name='Demo',
                           password=password, password_confirmation=password).items():
        page.fill('#' + key, value)
    page.check('#policy')
    page.click('form[action="register"] button[type=submit]')
    page.wait_for_url('**/dashboard*')
    assert page.context.browser.new_page().goto(URL + '/register').status == 403
    page.goto(URL + '/people/add')
    page.fill('input[name=first_name]', 'Ming')
    page.fill('input[name=last_name]', 'Lin')
    page.click('button[name=save]')
    page.wait_for_url(lambda u: '/people/' in u and '/add' not in u)
    link = page.url
    page.goto(link + '/edit')
    page.fill('input[name=firstname]', 'Mingyu')
    page.click('button[name=save]')
    page.wait_for_url(link)
    message = 'Booked a demo repair on Friday. Reference D-2026.'
    notes(page).fill(message)
    page.click('.notes form a.btn-primary')
    page.get_by_text(message).first.wait_for()
    page.screenshot(path='evidence/monica-note.png', full_page=True)
    compose('down')
    up()
    page.context.clear_cookies()
    page.goto(link)
    page.fill('input[name=email]', email)
    page.fill('input[name=password]', password)
    page.click('form[action="login"] button[type=submit]')
    page.wait_for_url(lambda u: '/login' not in u)
    page.goto(URL + '/people')
    page.get_by_role('link').filter(has_text='Mingyu').first.click()
    page.wait_for_url(link)
    notes(page)
    page.get_by_text(message).first.wait_for()
    page.screenshot(path='evidence/monica-restored.png', full_page=True)
    page.click('#link-delete-contact > a')
    page.click('#link-delete-contact button.btn-primary:visible')
    page.wait_for_url('**/people*')
    page.wait_for_function("() => !location.pathname.includes('/people/')")
    page.goto(link)
    assert 'Mingyu' not in page.locator('body').inner_text()
    print('Monica native registration, closed signup, contact create/update, note, restart, login, query & delete passed.')


if __name__ == '__main__':
    assert os.getenv('GITHUB_ACTIONS') == 'true' and os.getenv('RUNNER_ENVIRONMENT') == 'github-hosted'
    URL = 'http://127.0.0.1:18065'
    Path('evidence').mkdir(exist_ok=True)
    for field in ('DB_ROOT_PASSWORD', 'DB_PASSWORD', 'HASH_SALT', 'APP_KEY'):
        os.environ[field] = secrets.token_hex(16)
    images(['monica', 'mariadb'])
    try:
        up()
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            page = browser.new_page(viewport={'width': 1400, 'height': 980})
            page.set_default_timeout(20000)
            page.on('requestfailed', lambda req: print(req.method, req.url.split('?')[0], req.failure))
            try:
                check(page)
            except Exception:
                print('Failure location', page.url, page.locator('body').inner_text()[:1400])
                page.screenshot(path='evidence/monica-failure.png', full_page=True)
                raise
            finally:
                browser.close()
    finally:
        compose('down')
        assert not sp.check_output(['docker', 'ps', '-q', '--filter',
                                    'label=com.docker.compose.project=pp33-monica']).strip()
        print('All Monica project services stopped. Test volumes retained on disposable runner.')
