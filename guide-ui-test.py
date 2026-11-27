from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=true')
mock='<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("mock offline","NotSupportedError"));</script>'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(320,568),(390,844),(1280,800),(844,390)]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<500,is_mobile=w<500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(mock+html);page.locator('.guide-line').wait_for(timeout=7000)
  assert page.locator('#floating').count()==1 and page.locator('#floating .guide-line').count()==0
  assert page.evaluate('history.length')==0
  page.evaluate("showFloating({uid:'tester',name:'Bạn',text:'Chào mọi người!'})")
  assert page.locator('#floating .floating-msg').count()==1
  styles=page.evaluate('''()=>{let g=document.querySelector('.guide-text'),c=document.querySelector('.floating-msg');return [getComputedStyle(g).fontFamily,getComputedStyle(c).fontFamily,getComputedStyle(g).color,getComputedStyle(c).color]}''');assert styles[0]==styles[1] and styles[2]!=styles[3],styles
  positions=page.evaluate('''()=>{let e=document.querySelector('.guide-line'),a=e.getAnimations()[0];a.pause();a.currentTime=1800;let r=e.getBoundingClientRect();let y1=r.y,x1=r.x+r.width/2;a.currentTime=6500;r=e.getBoundingClientRect();return [x1,y1,r.y,innerWidth]}''');assert abs(positions[0]-positions[3]/2)<2 and positions[2]<positions[1]-30,positions
  page.evaluate("document.querySelector('.guide-line').getAnimations()[0].currentTime=5600;document.querySelector('.floating-msg').getAnimations()[0].currentTime=2200")
  check=page.evaluate("""()=>{let g=document.querySelector('.guide-text'),c=document.querySelector('.floating-msg'),m=document.querySelector('#menu'),r=m.getBoundingClientRect(),brand=document.querySelector('.header-brand').getBoundingClientRect(),right=document.querySelector('.right').getBoundingClientRect();return {guide:parseFloat(getComputedStyle(g).fontSize),chat:parseFloat(getComputedStyle(c).fontSize),opacity:+getComputedStyle(g.parentElement).opacity,chatOpacity:+getComputedStyle(c).opacity,x:r.x,y:r.y,buttonWidth:r.width,brandRight:brand.right,rightLeft:right.left,menuInHeader:!!m.closest('header')}}""")
  assert check['guide']<check['chat'] and 0<check['opacity']<check['chatOpacity'],check
  assert check['menuInHeader'] and check['x']<22 and check['y']<22 and check['buttonWidth']>=44 and check['brandRight']<=check['rightLeft']+1,check
  if w==390:page.screenshot(path='/mnt/data/NGHI-TI-V5.6.2-preview.png')
  rail=page.evaluate("""()=>{let d=document.querySelector('#durationHeaderIcon').getBoundingClientRect();let buttons=['dailyOpen','cheersOpen','lettersOpen'].map(id=>{let b=document.getElementById(id),r=b.getBoundingClientRect();return {x:r.x,y:r.y,right:r.right,bottom:r.bottom,label:b.getAttribute('aria-label'),text:b.innerText}});return {d:{right:d.right,bottom:d.bottom},buttons,notification:!!document.querySelector('#controls #notificationsOpen')}}""")
  assert rail['notification'] and all(abs(x['right']-rail['d']['right'])<1 and x['y']>=rail['d']['bottom'] and x['label'] and not x['text'].strip() for x in rail['buttons']),rail
  assert all(a['bottom']<=b['y'] for a,b in zip(rail['buttons'],rail['buttons'][1:])),rail
  page.locator('#dailyOpen').click();assert page.locator('#dailyDialog').is_visible();assert page.locator('#dailyQuestion').evaluate('e=>getComputedStyle(e).fontFamily')==styles[1];page.locator('[data-close="dailyDialog"]').click()
  page.locator('#lettersOpen').click();assert page.locator('#lettersDialog').is_visible();page.locator('[data-close="lettersDialog"]').click()
  page.locator('#menu').click();assert page.locator('#settings').is_visible();page.locator('[data-close="settings"]').click();
  page.locator('#room').select_option('quiet');assert page.locator('.guide-line').count()==0
  page.locator('#room').select_option('office');page.locator('#viewSelect').select_option('zen');assert page.locator('.guide-line').count()==0
  page.locator('#exitView').click();page.locator('#drinkSelect').select_option('bacxiu');assert page.locator('#modeLabel').inner_text()=='Bạc xỉu'
  page.locator('#durationSelect').select_option('180');assert page.evaluate('session.duration')==180
  assert not errors,errors
  print('PASS centered guide, upward animation, separate chat, quiet/zen, drink/timer:',w,h);page.close()
 page=b.new_page(reduced_motion='reduce');page.set_content(mock+html);page.locator('.guide-line').wait_for(timeout=7000);assert page.locator('.guide-line').evaluate('e=>getComputedStyle(e).animationName')=='guideQuietFade';print('PASS reduced-motion fallback');b.close()
