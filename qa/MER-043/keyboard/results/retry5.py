"""Run in a disposable copy of the patched Pages source. No real requests."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
root = Path(sys.argv[1] if len(sys.argv)>1 else '.')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium')
    print('Chromium', b.version)
    context=b.new_context(viewport={'width':320,'height':700},reduced_motion='reduce')
    def serve(route):
        if route.request.url=='https://qa.invalid/':
            return route.fulfill(path=root/'index.html')
        if route.request.url=='https://qa.invalid/assets/style.css':
            return route.fulfill(path=root/'assets/style.css')
        route.abort()
    context.route('**/*',serve)
    context.add_init_script('''window.calls=[];window.mode='hang';
    const timeout=window.setTimeout.bind(window);
    window.setTimeout=(fn,n,...args)=>timeout(fn,n===90000?5000:n,...args);
    window.fetch=async (url,opts)=>{
        if(url!=='/api/intake') throw new Error('blocked');
        calls.push([opts.headers['Idempotency-Key'],opts.body.get('intake_key')]);
        if(mode==='hang') return new Promise((_,reject)=>opts.signal.addEventListener('abort',()=>{
            window.aborted=true;reject(new Error('aborted'));
        }));
        if(mode==='bad') return new Response('invalid',{status:200});
        if(mode==='accepted') return Response.json({status:'accepted',ref:'QA-123',duplicate:true});
        throw new Error('blocked');
    };''')
    def setup(p, photo=b'AAAA'):
        p.set_default_timeout(90000)
        p.goto('https://qa.invalid/')
        p.locator('header .btn.small').first.evaluate('a=>a.click()')
        for field,value in [('name','QA-Name'),('email','qa@example.invalid'),('listing','https://listing.invalid')]:
            p.fill('#ff-'+field,value)
        attach(p, photo)
    def attach(p,photo):
        p.set_input_files('#ff-photo',dict(name='same.jpg',mimeType='image/jpeg',buffer=photo))
    def submit(p):
        p.evaluate('''()=>{const f=document.querySelector('#ff-form'); f.requestSubmit(); f.requestSubmit()}''')
    def result(p):
        p.wait_for_selector('#ff-error')
        assert p.is_enabled('#ff-submit') and p.is_enabled('#ff-photo')
        assert p.locator('#ff-error a').count()==1
        calls=p.evaluate('calls')
        assert all(a==b and a for a,b in calls)
        return calls
    p=context.new_page()
    setup(p)
    submit(p)
    seen=result(p)
    assert p.evaluate('window.aborted') and len(seen)==1
    old=seen[0][0]
    print('PASS double-submit, timeout, abort, email fallback and re-enable')
    setup(p)
    p.evaluate("mode='bad'")
    submit(p)
    assert result(p)==seen
    print('PASS reload with same data, malformed reply and stable multipart/header identity')
    attach(p,b'BBBB')
    p.once('dialog',lambda d:d.dismiss())
    submit(p)
    assert result(p)==seen
    p.once('dialog',lambda d:d.accept())
    submit(p)
    changed=result(p)
    assert len(changed)==2 and changed[-1][0]!=old
    attach(p,b'AAAA')
    p.once('dialog',lambda d:d.accept())
    submit(p)
    assert result(p)[-1][0]==old
    print('PASS same filename and size, changed bytes, explicit cancel/confirm and original identity restoration')
    q=context.new_page()
    setup(q)
    q.evaluate("mode='accepted'")
    submit(q)
    q.wait_for_selector('#ff-sent')
    assert q.evaluate('calls')==seen and 'QA-123' in q.inner_text('#ff-sent')
    q.locator('#fl-close').click()
    q.wait_for_selector('#fl-card',state='hidden')
    q.locator('header .btn.small').first.evaluate('a=>a.click()')
    q.wait_for_selector('#fl-slot #ff-sent')
    print('PASS second tab uses same identity, duplicate reference survives reopening')
    storage=p.evaluate('JSON.stringify([localStorage,sessionStorage])')
    assert all(x not in storage for x in ['QA-Name','qa@example.invalid','listing.invalid','same.jpg','AAAA','BBBB'])
    assert p.evaluate('document.documentElement.scrollWidth===innerWidth')
    print('PASS no raw fixture details in browser storage, 320px layout')
    b.close()
