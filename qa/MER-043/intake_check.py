from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
css=Path(sys.argv[2]).read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 print(b.version)
 for width in [320,390,1280]:
  page=b.new_page(viewport={'width':width,'height':800})
  seen=[]
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  def route(r):
   req=r.request
   if req.url=='https://example.test/':
    return r.fulfill(content_type='text/html',body=html)
   if req.url!='https://example.test/api/intake': return r.abort()
   assert req.method=='POST'
   seen.append(req.headers['idempotency-key'])
   if len(seen)==1:return r.abort()
   if len(seen)==2:return r.fulfill(status=503,body='unavailable')
   if len(seen)==3:return r.fulfill(status=422,json={'errors':{'photo':'Check your photo'}})
   return r.fulfill(json={'status':'accepted','duplicate':True,'ref':'<em>TEST</em>'})
  page.route('**/*',route)
  page.goto('https://example.test/')
  page.add_style_tag(content=css)
  page.emulate_media(reduced_motion='reduce')
  page.locator('header .btn.small').first.evaluate('a=>a.click()')
  page.wait_for_selector('#fl-slot #ff-form')
  for n in range(4):
   page.eval_on_selector('#ff-form','f=>f.dispatchEvent(new Event("submit",{cancelable:true}))')
   if n<3:
    page.wait_for_function('!document.querySelector("#ff-submit").disabled')
    assert page.locator('#ff-form').evaluate('f=>f.style.display!=="none"')
    if n<2:assert page.locator('#ff-error a').get_attribute('href').startswith('mailto:hello@sofritostudio.com')
    else:assert page.locator('#ff-error').inner_text()=='Check your photo'
  page.wait_for_function('document.querySelector("#ff-sent").style.display==="block"')
  assert len(seen)==4 and len(set(seen))==1 and seen[0]
  assert page.locator('#ff-sent em').count()==0
  assert '<em>TEST</em>' in page.locator('#ff-sent').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#fl-close').evaluate('e=>e.click()')
  page.wait_for_timeout(500)
  page.locator('header .btn.small').first.evaluate('a=>a.click()')
  page.wait_for_timeout(150)
  assert page.locator('#fl-slot #ff-sent').is_visible(),errors
  print(width,'receipt survives reopening','PASS network loss, 503, 422, duplicate receipt, retry key, literal reference, page width')
  page.close()
