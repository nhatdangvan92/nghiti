from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=true')
mock='<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("mock offline","NotSupportedError"));</script>'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(390,844),(1280,800),(844,390)]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<500,is_mobile=w<500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(mock+html);page.locator('.guide-line').wait_for(timeout=7000)
  assert page.locator('#floating').count()==1 and page.locator('#floating .guide-line').count()==0
  assert page.evaluate('history.length')==0
  page.evaluate("showFloating({uid:'tester',name:'Bạn',text:'Chào mọi người!'})")
  assert page.locator('#floating .floating-msg').count()==1
  styles=page.evaluate('''()=>{let g=document.querySelector('.guide-text'),c=document.querySelector('.floating-msg');return [getComputedStyle(g).fontFamily,getComputedStyle(c).fontFamily,getComputedStyle(g).color,getComputedStyle(c).color]}''');assert styles[0]!=styles[1] and styles[2]!=styles[3],styles
  positions=page.evaluate('''()=>{let e=document.querySelector('.guide-line'),a=e.getAnimations()[0];a.pause();a.currentTime=1800;let r=e.getBoundingClientRect();let y1=r.y,x1=r.x+r.width/2;a.currentTime=6500;r=e.getBoundingClientRect();return [x1,y1,r.y,innerWidth]}''');assert abs(positions[0]-positions[3]/2)<2 and positions[2]<positions[1]-30,positions
  page.evaluate("document.querySelector('.guide-line').getAnimations()[0].currentTime=5600;document.querySelector('.floating-msg').getAnimations()[0].currentTime=2200")
  if w==390:page.screenshot(path='/mnt/data/NGHI-TI-V5.5.4.1-guide-preview.png')
  page.locator('#room').select_option('quiet');assert page.locator('.guide-line').count()==0
  page.locator('#room').select_option('office');page.locator('#viewSelect').select_option('zen');assert page.locator('.guide-line').count()==0
  page.locator('#exitView').click();page.locator('#drinkSelect').select_option('bacxiu');assert page.locator('#modeLabel').inner_text()=='Bạc xỉu'
  page.locator('#durationSelect').select_option('180');assert page.evaluate('session.duration')==180
  assert not errors,errors
  print('PASS centered guide, upward animation, separate chat, quiet/zen, drink/timer:',w,h);page.close()
 page=b.new_page(reduced_motion='reduce');page.set_content(mock+html);page.locator('.guide-line').wait_for(timeout=7000);assert page.locator('.guide-line').evaluate('e=>getComputedStyle(e).animationName')=='guideFade';print('PASS reduced-motion fallback');b.close()
