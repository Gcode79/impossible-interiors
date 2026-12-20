"""Keyboard acceptance against a disposable, offline MER-043 capture."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1])
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/chromium')
    print('Chromium', b.version)
    for motion, width in [('reduce', 360), ('no-preference', 1280)]:
        page = b.new_page(viewport={'width':width, 'height':780}, reduced_motion=motion,
                          service_workers='block')
        page.set_default_timeout(90000)

        def serve(route):
            if route.request.url == 'https://qa.invalid/':
                return route.fulfill(path=root/'index.html')
            if route.request.url == 'https://qa.invalid/assets/style.css':
                return route.fulfill(path=root/'assets/style.css')
            route.abort()

        page.route('**/*', serve)
        page.add_init_script("""window.calls = 0;
        window.fetch = async (url, opts) => {
            if (url !== '/api/intake') throw Error('unexpected API');
            return ++calls === 1 ? new Response('bad') :
                Response.json({status:'accepted',ref:'QA-456'});
        }""")
        page.goto('https://qa.invalid/',wait_until='domcontentloaded')
        opener = page.locator('header .btn.small').first

        def focused(name):
            actual = page.evaluate('document.activeElement.id')
            assert actual == name, (name,actual)

        def activate():
            opener.focus()
            page.keyboard.press('Enter')
            page.wait_for_selector('#fl-card.open')

        def close():
            page.keyboard.press('Escape')
            page.wait_for_selector('#fl-card',state='hidden')
            assert opener.evaluate('el=>document.activeElement === el')

        activate()
        print(width, motion, 'initial focus',page.evaluate('document.activeElement.tagName + " " + document.activeElement.className'))
        focused('ff-name')
        page.keyboard.press('Shift+Tab')
        focused('fl-close')
        page.keyboard.press('Shift+Tab')
        assert page.locator('#fl-card .form-note a:focus').count() == 1
        page.keyboard.press('Tab')
        focused('fl-close')
        close()
        activate()
        for field, value in [('name','QA'),('email','qa@example.invalid'),('listing','https://listing.invalid/')]:
            page.fill('#ff-'+field, value)
        page.set_input_files('#ff-photo', dict(name='fixture.jpg',mimeType='image/jpeg',buffer=b'fixture'))
        page.locator('#ff-submit').press('Enter')
        page.wait_for_selector('#ff-error')
        focused('ff-error')
        page.keyboard.press('Tab')
        assert page.locator('#ff-error a:focus').count() == 1
        page.locator('#ff-submit').press('Enter')
        page.wait_for_selector('#ff-sent')
        focused('ff-sent')
        assert 'QA-456' in page.inner_text('#ff-sent')
        close()
        activate()
        focused('ff-sent')
        assert page.evaluate('calls') == 2
        close()
        print('PASS opening, focus wrap, Escape, focus restoration, uncertain retry, receipt and reopening')
        page.close()
    b.close()
