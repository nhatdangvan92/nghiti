from playwright.sync_api import sync_playwright
from pathlib import Path
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=true')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w,h in [(360,640),(390,844),(844,390),(1280,800)]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w<500,is_mobile=w<500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("mock offline","NotSupportedError"));</script>'+html);page.wait_for_timeout(400)
  page.locator('#room').select_option('rain');page.locator('#shareOpen').click();assert page.locator('#shareDialog').is_visible();assert page.locator('#inviteLink').input_value()=='https://nghiti.onrender.com/?room=rain'
  old=page.locator('#inviteText').inner_text();page.locator('#shuffleInvite').click();assert old!=page.locator('#inviteText').inner_text()
  page.locator('#showQR').click();assert page.locator('#inviteQR').is_visible();assert page.evaluate('document.querySelector("#inviteQR").naturalWidth>0')
  page.locator('#checkin').click();page.wait_for_function('checkinBlob && checkinBlob.size>1000',timeout=5000);assert page.locator('#saveCheckin').is_visible()
  if w==390:page.screenshot(path='/tmp/NGHI-TI-V5.5.3-sharing.png');Path('/tmp/NGHI-TI-V5.5.3-checkin.png').write_bytes(__import__('base64').b64decode(page.evaluate('$("checkinCanvas").toDataURL().split(",")[1]')))
  page.locator('#feedbackOpen').click();page.locator('#openFeedbackForm').click();page.locator('#feedbackRating').select_option('5');page.locator('#feedbackSend').click();assert 'demo' in page.locator('#feedbackStatus').inner_text();assert not errors,errors
  page.close();print('PASS simulated UI',w,h)
 # Verify incoming room using a query override in the offline test document
 page=b.new_page();page.set_content('<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new Error("offline"));</script>'+html.replace('new URLSearchParams(location.search).get("room")','new URLSearchParams("?room=street").get("room")'));assert page.evaluate('room==="street" && audio.room==="street"');print('PASS invite room parsing (simulated query)');b.close()
