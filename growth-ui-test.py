from playwright.sync_api import sync_playwright
import subprocess,tempfile,os,time,urllib.request,urllib.error,base64,json,re
from pathlib import Path
base='http://127.0.0.1:19657'
with tempfile.TemporaryDirectory() as d:
 env=dict(os.environ,PORT='19657',NODE_ENV='test',DATA_DIR=d,ENABLE_BOT='0',ENABLE_RSS='0',TURSO_DATABASE_URL='',TURSO_AUTH_TOKEN='',ADMIN_PASSWORD='test-password-long-enough',GA_MEASUREMENT_ID='G-TEST1234')
 proc=subprocess.Popen(['node','server.cjs'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  for i in range(60):
   try:urllib.request.urlopen(base+'/healthz',timeout=1);break
   except:time.sleep(.1)
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);errors=[]
   for w,h in [(390,844),(320,700),(1280,800),(844,390)]:
    ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=1);page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));reqs=[];cookie=urllib.request.urlopen(base).headers['Set-Cookie'].split(';')[0]
    def http(source,url,body):
     reqs.append(url)
     req=urllib.request.Request(base+url,data=body.encode() if body else None,headers={'Cookie':cookie,'Content-Type':'application/json'})
     try:
      with urllib.request.urlopen(req,timeout=4) as r:return {'status':r.status,'body':json.load(r)}
     except urllib.error.HTTPError as e:return {'status':e.code,'body':json.load(e)}
    page.expose_binding('testHttp',http)
    # about:blank sandbox: synthetic HTTPS URL and storage, actual server through bridge, GA tag simulated (no external network).
    script=Path('growth.js').read_text().replace("'use strict';", "'use strict';const location=new URL(window.testURL),localStorage=window.testStorage,sessionStorage=window.testSession,crypto={getRandomValues:a=>window.crypto.getRandomValues(a),randomUUID:()=> 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g,c=>(c==='x'?Math.random()*16|0:(Math.random()*4|0)+8).toString(16))};",1)
    def show(route,choice=''):
     data=urllib.request.urlopen(base+route).read().decode();data=re.sub(r'<script src="/growth.js" defer></script>','',data);data=re.sub(r'src="(/og/[^\"]+\.png)"',lambda m:'src="data:image/png;base64,'+base64.b64encode(Path(m[1][1:]).read_bytes()).decode()+'"',data)
     mock="""<script>window.testURL=%s;window.testStorage={v:%s?{nghitiAnalytics57:%s}:{},getItem(k){return this.v[k]||null},setItem(k,v){this.v[k]=v}};window.testSession={v:{},getItem(k){return this.v[k]||null},setItem(k,v){this.v[k]=v}};window.fetch=async(url,o={})=>{let r=await testHttp(url,o.body||'');return new Response(JSON.stringify(r.body),{status:r.status,headers:{'Content-Type':'application/json'}})};window.EventSource=class extends EventTarget{close(){}};HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException('mock stream','NotSupportedError'));window.gaTags=[];let origAppend=document.head.append.bind(document.head);document.head.append=(...els)=>{for(let el of els){if(el.tagName==='SCRIPT'&&el.src.includes('googletagmanager'))gaTags.push(el.src);else origAppend(el)}};</script>"""%(json.dumps('https://nghiti.onrender.com'+route),json.dumps(choice),json.dumps(choice))
     # install bridge after head exists; script after body, before close.
     data=data.replace('</head>',mock+'</head>').replace('</body>','<script>'+script+'</script></body>');page.set_content(data)
    show('/ca-phe-online?utm_source=tiktok&ref=r-1234567890abcdef');page.wait_for_selector('#growthPrompt');assert page.evaluate('gaTags.length')==0;assert not any('/api/growth' in x for x in reqs);assert page.locator('h1').is_visible();im=page.locator('img.cover').bounding_box();assert abs(im['width']/im['height']-1200/630)<.02;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.locator('#growthPrompt [data-y]').click();page.wait_for_function('window.dataLayer?.length>0');page.wait_for_timeout(300);assert page.evaluate('gaTags.length')==1 and any('/api/growth' in x for x in reqs);assert 'page_location' in page.evaluate('JSON.stringify(window.dataLayer)');page.locator('[data-analytics-settings]').click();page.locator('#growthConsentDialog [data-n]').click();assert page.evaluate('testStorage.getItem("nghitiAnalytics57")')=='no';assert page.evaluate('window["ga-disable-G-TEST1234"]')==True
    # Use fresh pages for navigation to avoid old in-memory app timers.
    if w==1280:page.evaluate('window.scrollTo(0,0)');page.screenshot(path='/mnt/data/NGHI-TI-V5.7-seo-desktop.png')
    page.close();page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.expose_binding('testHttp',http);show('/blog/nghi-ngan-khong-luot-mang','no');assert page.evaluate('gaTags.length')==0;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    if w==390:page.screenshot(path='/mnt/data/NGHI-TI-V5.7-blog-mobile.png')
    page.close();page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.expose_binding('testHttp',http);show('/','no');page.wait_for_selector('#menu');page.locator('#menu').click();assert page.locator('#settings').is_visible();assert page.locator('a[href="/blog"]').is_visible();assert page.locator('[data-analytics-settings]').first.is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');print('PASS Chromium',w,h,'SEO/blog, consent, simulated GA, root navigation');ctx.close()
   ctx=browser.new_context(viewport={'width':1280,'height':800});page=ctx.new_page();creds=base64.b64encode(b'admin:test-password-long-enough').decode();req=urllib.request.Request(base+'/admin',headers={'Authorization':'Basic '+creds});html=urllib.request.urlopen(req).read().decode();page.set_content(html);assert page.locator('h1').inner_text()=='Growth Dashboard';page.screenshot(path='/mnt/data/NGHI-TI-V5.7-dashboard.png');ctx.close();browser.close();assert not errors,errors;print('PASS admin dashboard rendering, no page errors')
 finally:proc.terminate();proc.wait(timeout=5)
