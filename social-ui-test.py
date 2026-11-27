from playwright.sync_api import sync_playwright
import subprocess,tempfile,os,time,urllib.request,urllib.error,threading,queue,json
from pathlib import Path
base='http://127.0.0.1:19561'
with tempfile.TemporaryDirectory() as d:
 env=dict(os.environ,PORT='19561',NODE_ENV='test',DATA_DIR=d,ENABLE_BOT='0',ENABLE_RSS='0',TURSO_DATABASE_URL='',TURSO_AUTH_TOKEN='')
 proc=subprocess.Popen(['node','server.cjs'],env=env,stdout=subprocess.DEVNULL)
 try:
  for i in range(50):
   try: urllib.request.urlopen(base+'/healthz',timeout=1);break
   except:time.sleep(.1)
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
   errors=[]
   def client(w,h):
    ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<500,is_mobile=w<500)
    page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
    cookie=urllib.request.urlopen(base).headers['Set-Cookie'].split(';')[0]
    events={};serial=[0]
    def http(source,url,body):
     if url.startswith('/api/radio'):return {'status':200,'body':{'ok':False,'data':[]}}
     req=urllib.request.Request(base+url,data=body.encode() if body else None,headers={'Cookie':cookie,'Content-Type':'application/json'})
     try:
      with urllib.request.urlopen(req,timeout=4) as r:return {'status':r.status,'body':json.load(r)}
     except urllib.error.HTTPError as e:return {'status':e.code,'body':json.load(e)}
    def begin(source,url):
     serial[0]+=1;k=str(serial[0]);q=queue.Queue();events[k]=q
     def read():
      try:
       with urllib.request.urlopen(urllib.request.Request(base+url,headers={'Cookie':cookie}),timeout=30) as r:
        event=None
        for line in r:
         t=line.decode().strip()
         if t.startswith('event: '):event=t[7:]
         if t.startswith('data: ') and event:q.put([event,t[6:]]);event=None
      except Exception:pass
     threading.Thread(target=read,daemon=True).start();return k
    def poll(source,k):
     q=events.get(k);out=[]
     if q:
      while not q.empty():out.append(q.get_nowait())
     return out
    page.expose_binding('testHttp',http);page.expose_binding('testEvents',begin);page.expose_binding('testPoll',poll)
    mock="""<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException('mock stream','NotSupportedError'));window.fetch=async(url,o={})=>{let r=await testHttp(url,o.body||'');return new Response(JSON.stringify(r.body),{status:r.status,headers:{'Content-Type':'application/json'}})};window.EventSource=class extends EventTarget{constructor(url){super();this.closed=false;testEvents(url).then(k=>{this.timer=setInterval(async()=>{if(this.closed)return;for(let [e,data] of await testPoll(k))if(!this.closed)this.dispatchEvent(new MessageEvent(e,{data}))},100)})}close(){this.closed=true;clearInterval(this.timer)}};</script>"""
    page.set_content(mock+Path('index.html').read_text());page.wait_for_function('connected');page.wait_for_function('!document.querySelector("#welcomeAudio").open');return page
   a=client(1280,800);b=client(390,844)
   for page in [a,b]:
    page.wait_for_function('todayDaily!==\"\"')
    page.evaluate("session.duration=600;restart(false)")
    assert page.locator('#socialMissing').count()==0
    assert page.locator('.social-dock').bounding_box()['width']<=page.viewport_size['width']
    page.locator('#dailyOpen').click();page.wait_for_function("document.querySelector('#dailyQuestion').textContent.length>10")
   a.locator('#dailyText').fill('Chào buổi sáng từ máy tính!');a.locator('#dailyForm button').click();a.get_by_text('Chào buổi sáng từ máy tính!',exact=True).wait_for()
   b.locator('#dailyToday').click();b.get_by_text('Chào buổi sáng từ máy tính!',exact=True).wait_for();b.locator('#dailyPosts button').first.click();b.wait_for_function("document.querySelector('#dailyPosts button').textContent==='♥ 1'")
   b.screenshot(path='/mnt/data/NGHI-TI-V5.6-daily-mobile.png')
   for p in [a,b]:p.locator('[data-close="dailyDialog"]').click()
   a.locator('#lettersOpen').click();a.locator('#letterText').fill('Chúc bạn một ngày dễ chịu nhé!');a.locator('#letterForm button').click();a.get_by_text('Cảm ơn bạn đã để lại một chút ấm áp.').wait_for();a.locator('[data-close="lettersDialog"]').click()
   b.locator('#lettersOpen').click();b.locator('#letterRead').click();b.get_by_text('Chúc bạn một ngày dễ chịu nhé!',exact=True).wait_for();b.locator('#letterResult button').first.click();b.wait_for_function("document.querySelector('#letterResult button').textContent==='♥ 1'");b.screenshot(path='/mnt/data/NGHI-TI-V5.6-letter-mobile.png');b.locator('[data-close="lettersDialog"]').click()
   a.locator('#notificationsOpen').click();a.get_by_text('Chúc bạn một ngày dễ chịu nhé!',exact=True).wait_for();assert '1 lượt đọc' in a.locator('#noticePosts').inner_text();a.locator('[data-close="notificationsDialog"]').click()
   # Browser sound user gesture; measure actual tone calls and amounts before/after.
   for p in [a,b]:
    p.locator('#sound').click();p.wait_for_function('audio.enabled');p.evaluate("window.tones=[];let original=audio.tone.bind(audio);audio.tone=(...args)=>{window.tones.push(args);return original(...args)};session.reset();session.duration=600")
   b.locator('#drinkSelect').select_option('bacxiu');a.locator('#cheersOpen').click();a.locator('#cheersInvite').click();b.locator('#cheersIncoming').wait_for();b.locator('#cheersAccept').click();a.locator('#cheersEffect').wait_for();b.locator('#cheersEffect').wait_for();a.wait_for_timeout(1150);a.screenshot(path='/mnt/data/NGHI-TI-V5.6-cheers-desktop.png');assert a.evaluate('session.manualSips')==1;assert b.evaluate('session.manualSips')==1;assert a.evaluate('tones.some(x=>x[2]===2240)');assert b.evaluate('tones.some(x=>x[2]===2240)');a.locator('#cheersEffect').wait_for(state='hidden');b.locator('#cheersEffect').wait_for(state='hidden')
   print('PASS Chromium desktop/mobile 2 clients via HTTP/SSE bridge: daily answers, hearts, letters, notifications, invitation, synced effect, sip and clink audio oscillator')
   for w,h in [(320,568),(844,390)]:
    c=client(w,h);dock=c.locator('#controls').bounding_box();assert dock['x']>=0 and dock['x']+dock['width']<=w+1,(w,h,dock);c.locator('#dailyOpen').click();assert c.locator('#dailyDialog').is_visible();c.locator('[data-close="dailyDialog"]').click();c.locator('#lettersOpen').click();assert c.locator('#lettersDialog').is_visible();c.evaluate('source?.close()');c.wait_for_timeout(200);c.context.close()
   assert not errors,errors;print('PASS compact 320px and landscape 844x390; no JS exceptions');a.evaluate('source?.close()');b.evaluate('source?.close()');a.wait_for_timeout(250);browser.close()
 finally:proc.terminate();proc.wait(timeout=5)
