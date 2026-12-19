from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil, subprocess, tempfile, os
os.chdir(Path(__file__).resolve().parent)
scratch=tempfile.TemporaryDirectory(dir='.')
base=Path(scratch.name)
(base/'assets').mkdir()
shutil.copy('live/home.html',base/'index.html')
shutil.copy('live/assets/style.css',base/'assets/style.css')
subprocess.run(['patch','-R','-p1'],input=Path('pricing.patch').read_bytes(),cwd=base,check=True)
subprocess.run(['sha256sum','-c','../ii-qa/qa/MER-043/snapshot.sha256'],cwd=base,check=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 print(b.version)
 for d,w in [(str(base),320),('ii-verify',320),('ii-verify',375)]:
  p=b.new_page(viewport=dict(width=w,height=568),is_mobile=True,has_touch=True)
  p.set_default_timeout(3000)
  seen=[]
  def route(r):
   u=r.request.url
   if u=='https://qa.invalid/':return r.fulfill(path=d+'/index.html')
   if '/assets/style.css' in u:return r.fulfill(path=d+'/assets/style.css')
   if u=='https://qa.invalid/api/intake':
    seen.append(r.request.headers.get('idempotency-key'))
    if len(seen)==1:return r.fulfill(status=200,body='broken')
    return r.fulfill(json=dict(status='accepted',ref='QA-123'))
   r.abort()
  p.route('**/*',route)
  p.goto('https://qa.invalid/')
  if w==320:
   for size in [320,340,360,375,390,719,720,768,1280]:
    p.set_viewport_size(dict(width=size,height=568))
    print('baseline' if d==str(base) else 'candidate',size,p.eval_on_selector('.price-card',"""e=>({nowrap:getComputedStyle(e.querySelector('td')).whiteSpace,page:document.documentElement.scrollWidth,card:e.scrollWidth-e.clientWidth,right:Math.round(e.querySelector('table').getBoundingClientRect().right)})"""))
   p.set_viewport_size(dict(width=w,height=568))
  key=p.input_value('#ff-key')
  p.reload()
  print(d,w,'reload changed key',key!=p.input_value('#ff-key'),'pricing overflow',p.eval_on_selector('.price-card','e=>e.scrollWidth-e.clientWidth'))
  def opencard():
   p.locator('header .btn.small').first.evaluate('a=>a.click()')
   p.wait_for_timeout(550)
  opencard()
  p.tap('#ff-submit')
  assert not seen
  for k,v in zip(['name','email','listing'],['QA','qa@example.invalid','https://listing.invalid']):p.fill('#ff-'+k,v)
  p.set_input_files('#ff-photo',dict(name='q.jpg',mimeType='image/jpeg',buffer=b'fake'))
  p.tap('#ff-submit')
  p.wait_for_selector('#ff-error')
  print('fallback',p.inner_text('#ff-error'),p.locator('#ff-error a').count())
  p.keyboard.press('Escape')
  p.wait_for_timeout(500)
  opencard()
  p.tap('#ff-submit')
  p.wait_for_selector('#ff-sent')
  print('same retry',seen[0]==seen[1],'receipt',p.inner_text('#ff-sent'),p.locator('#ff-sent').bounding_box())
  p.keyboard.press('Escape')
  p.wait_for_timeout(500)
  opencard()
  print('reopen receipt',p.locator('#fl-slot #ff-sent').is_visible(),'width',p.evaluate('document.documentElement.scrollWidth'))
