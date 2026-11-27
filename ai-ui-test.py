from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=true')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(320,568),(390,844),(1280,800),(844,390)]:
  page=b.new_page(viewport={'width':w,'height':h});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("mock offline","NotSupportedError"));</script>'+html)
  page.locator('#openchat').click();assert page.locator('#chatDisclosure').is_visible();assert 'AI' in page.locator('#chatDisclosure').inner_text();r=page.locator('#composer').bounding_box();assert r['x']>=0 and r['x']+r['width']<=w+1 and r['y']>=0
  page.locator('#closechat').click();page.evaluate("addMessage({id:'testai',uid:'nghiti-bot',name:'Chị Hạnh Kế toán',bot:true,text:'Deadline nhiều thật, nghỉ tí nha!',kind:'conversation'})")
  assert page.locator('.floating-msg.bot .ai-mark').inner_text().strip()=='✦'
  page.locator('#menu').click();page.locator('#botToggle').uncheck();assert page.locator('.floating-msg.bot').count()==0
  page.locator('[data-close="settings"]').click();assert not errors,errors;print('PASS: chat disclosure, AI marker, opt-out, layout',w,h);page.close()
 b.close()
