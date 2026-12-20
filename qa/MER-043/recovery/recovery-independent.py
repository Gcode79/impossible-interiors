from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 print(b.version)
 for build in ['ii-verify','ii-recovery']:
  ctx=b.new_context()
  ctx.add_init_script("""let timer=window.setTimeout;window.setTimeout=(fn,t,...a)=>timer(fn,t===90000?250:t,...a);window.calls=[];window.fetch=(u,o)=>{calls.push([o.headers['Idempotency-Key'],o.body.get('intake_key')]);return new Promise((resolve,reject)=>{o.signal?.addEventListener('abort',()=>reject(new Error('abort')));if(window.mode==='fail')reject(new Error('network'));if(window.mode==='ok')resolve(new Response(JSON.stringify({status:'accepted',duplicate:true})))})}""")
  ctx.route('**/*',lambda r:r.fulfill(path=build+'/index.html') if r.request.url=='https://qa.invalid/' else r.abort())
  def setup():
   p=ctx.new_page()
   p.goto('https://qa.invalid/')
   p.on('dialog',lambda d:d.accept() if accept else d.dismiss())
   return p
  def submit(p,photo='A',n=1,mode='fail'):
   p.evaluate("""([photo,n,mode])=>{window.mode=mode;let f=document.querySelector('#ff-form');f.elements.name.value='QA';f.elements.email.value='qa@example.invalid';f.elements.listing_link.value='https://qa.invalid';let dt=new DataTransfer();dt.items.add(new File([photo],'same.jpg',{type:'image/jpeg'}));f.elements.photo.files=dt.files;for(let i=0;i<n;i++)f.requestSubmit()}""",[photo,n,mode])
  accept=False
  p=setup()
  submit(p,n=2,mode='stall')
  p.wait_for_timeout(450)
  calls=p.evaluate('calls')
  print(build,len(calls),'stall restored',p.is_enabled('#ff-submit'),'fallback',p.locator('#ff-error a').count())
  key=calls[0][0]
  p.reload()
  submit(p);p.wait_for_timeout(100)
  print('refresh same',key==p.evaluate('calls[0][0]'))
  submit(p);p.wait_for_timeout(100)
  print('retry same',p.evaluate('calls[0][0]===calls[1][0]'))
  submit(p,'B');p.wait_for_timeout(100)
  print('cancel stopped',p.evaluate('calls.length===2'))
  accept=True
  submit(p,'B',mode='ok');p.wait_for_timeout(100)
  print('changed key',p.evaluate('calls.at(-1)[0]!==calls[0][0]'),'matching body',p.evaluate('calls.every(([a,b])=>a===b)'),'receipt',p.locator('#ff-sent').text_content())
  q=setup();r=setup()
  submit(q,mode='stall');submit(r,mode='stall');q.wait_for_timeout(100)
  print('parallel tabs',q.evaluate('calls.length')+r.evaluate('calls.length'),'equal keys',q.evaluate('calls[0][0]')==r.evaluate('calls[0][0]'))
