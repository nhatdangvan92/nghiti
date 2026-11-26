from playwright.sync_api import sync_playwright
from pathlib import Path
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=true')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(390,844),(360,640),(1280,800),(844,390)]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<500,is_mobile=w<500)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("mock offline","NotSupportedError"));</script>'+html);page.wait_for_timeout(400)
  assert page.evaluate('renderer.hit && renderer.front.naturalWidth>0 && renderer.textures.coffeeLiquid.naturalWidth>0 && renderer.textures.teaLiquid.naturalWidth>0')
  assert page.evaluate('document.documentElement.scrollHeight<=innerHeight+1');assert page.locator('#timer').inner_text()=='01:30'
  for sel in ['#room','#radioSelect','#trackSelect','#durationSelect','#viewSelect','#drinkSelect','#musicStop','#menu']:
   r=page.locator(sel).bounding_box(); assert r and r['x']>=0 and r['y']>=0 and r['x']+r['width']<=w+1 and r['y']+r['height']<=h+1,(sel,r,w,h)
  assert page.evaluate('Array.from(document.querySelectorAll(".icon-select select")).every(s=>getComputedStyle(s).opacity==="0")')
  for duration in [150,180,300,600,90]:
   page.locator('#durationSelect').select_option(str(duration));assert page.evaluate(f'session.duration==={duration} && session.amount===1 && session.elapsed<1');assert page.locator('#timer').inner_text()==f'{duration//60:02d}:{duration%60:02d}'
  if w==390:page.screenshot(path='/mnt/data/NGHI-TI-V5.5.1-mobile.png')
  if w==1280:page.screenshot(path='/mnt/data/NGHI-TI-V5.5.1-desktop.png')
  def sip():
   xy=page.evaluate('({x:renderer.hit.cx,y:renderer.hit.cy})');page.mouse.click(xy['x'],xy['y'])
  sip();assert page.evaluate('session.amount===.95 && session.elapsed<5');assert page.locator('#composer').is_hidden()
  sip();assert page.evaluate('session.amount===.95')
  page.wait_for_timeout(470);sip();assert page.evaluate('session.amount===.90')
  page.locator('#drinkSelect').select_option('tea');assert page.evaluate('mode==="tea" && session.amount===1');page.wait_for_timeout(150);sip();assert page.evaluate('session.amount===.95')
  if w==390:page.wait_for_timeout(800);page.screenshot(path='/mnt/data/NGHI-TI-V5.5.1-tea.png')
  page.locator('#room').select_option('quiet');assert page.locator('#openchat').is_hidden();assert page.evaluate('room==="quiet"')
  page.locator('#room').select_option('street');assert page.evaluate('room==="street" && audio.room==="street"');page.locator('#room').select_option('rain')
  page.mouse.click(w*.45,80);assert page.locator('#composer').is_visible();page.locator('#message').fill('Nghỉ tí thôi!');page.locator('#send').click();assert page.locator('.floating-msg').count()==1;assert page.locator('#composer').is_hidden()
  page.evaluate('localBot();localBot();');assert page.locator('.floating-msg.bot').count()==2;names=page.locator('.floating-msg.bot small').all_text_contents();assert len(set(names))==2 and all('Bot' not in x and x.startswith('✦ ') for x in names)
  if w==390:page.wait_for_timeout(900);page.screenshot(path='/mnt/data/NGHI-TI-V5.5.1-bot.png')
  page.locator('#trackSelect').select_option('0');page.wait_for_timeout(400);assert page.evaluate('music.kind==="music" && music.ctx.state==="running" && music.step>0')
  page.locator('#musicStop').click();assert page.evaluate('music.kind==="off" && music.tick===null');assert page.locator('#trackSelect').input_value()==''
  page.locator('#radioSelect').select_option('load');assert 'FM mở rộng cần máy chủ' in page.locator('#musicStatus').inner_text()
  page.locator('#sound').click();page.wait_for_timeout(100);assert page.evaluate('audio.enabled && audio.ctx.state==="running"');page.locator('#sound').click()
  page.locator('#menu').click();page.locator('#botToggle').uncheck();assert page.locator('.floating-msg.bot').count()==0;page.locator('[data-close="settings"]').click()
  page.evaluate('session.elapsed=session.duration-.01');page.wait_for_timeout(200);assert page.locator('#finished').is_visible();page.locator('#again').click();assert page.evaluate('session.elapsed<2 && session.amount===1 && session.duration===90')
  if w==390:
   page.wait_for_timeout(10500);assert page.locator('.floating-msg').count()==0;assert page.locator('#controls').is_visible();assert page.evaluate('getComputedStyle(document.querySelector("#controls")).opacity==="1"');print('PASS: chat expires, controls remain visible after idle')
  assert not errors,errors
  print(f'PASS: {w}x{h} persistent selects, glass hit test both modes, cooldown, room, floating chat, bot rotation/mute, music, offline FM state, sound and timer (Chromium offline)')
  page.close()
 b.close()
