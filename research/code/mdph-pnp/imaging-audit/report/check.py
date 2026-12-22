"""Optional browser smoke test, run after build.py using Playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from os import environ

def check():
    errors = []
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=environ.get("CHROMIUM"),args=['--no-sandbox'])
        page=browser.new_page(viewport={"width":1460,"height":1246})
        page.on("pageerror",lambda exc: errors.append(str(exc)))
        page.goto(Path(__file__).with_name("MDPH-Imaging-Audit.html").resolve().as_uri())
        page.set_default_timeout(3000)
        print(errors)
        page.screenshot(path=Path(__file__).with_name("preview.png"))
        print(page.locator("#overview").inner_text())
        for i in range(page.locator("#tabs button").count()):
            page.locator("#tabs button").nth(i).click()
            print(page.locator("#title").inner_text(),page.locator("#steps").inner_text())
            assert page.locator("#grid .view").count()==6
            assert page.evaluate("document.querySelector('#grid .key .legend span').getBoundingClientRect().left < document.querySelector('#grid .key .legend span:last-child').getBoundingClientRect().left")
            assert "NaN" not in page.locator("body").inner_text()
            page.locator("#pixel").uncheck()
            page.locator("#pixel").check()
            page.locator("#steps button").first.click()
            page.locator("#grid .view").first.click(position={"x":34,"y":34})
            print(page.locator("#where").inner_text())
            page.locator("#case").select_option(index=page.locator("#case option").count()-1)
            page.locator("#optA").select_option(index=0)
            page.locator("#optB").select_option(index=1)
            page.locator("#sort").select_option(index=1)
            page.locator("#scope button").last.click()
            page.locator("#zoom button").last.click()
            page.locator("#error").uncheck()
            assert page.locator("#grid .err").count()==0
            page.locator("#error").check()
            assert page.locator("#grid .err").count()==5
            assert not errors, errors
        page.set_viewport_size({"width":390,"height":844})
        page.locator("#tabs button").first.click()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        with page.expect_download() as dl:
            page.locator("#download").click()
        print(dl.value.suggested_filename,dl.value.path().stat().st_size)
        assert not errors,errors
        browser.close()
if __name__=='__main__':
    check()
