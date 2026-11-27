from playwright.sync_api import sync_playwright
from pathlib import Path
html=Path('index.html').read_text().replace("offline=location.protocol==='file:'||new URLSearchParams(location.search).get('demo')==='1'",'offline=false')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 # Inline fixtures exercise UI, not external network or playback.
 page.set_content('<script>HTMLMediaElement.prototype.play=()=>Promise.reject(new DOMException("offline","NotSupportedError"));window.EventSource=class {addEventListener(n,f){if(n==="welcome")setTimeout(()=>f({data:JSON.stringify({me:{id:"test",name:"Test"},history:[],counts:{total:1,rooms:{office:1}}})}),50)}close(){}};window.fetch=async url=>({ok:true,headers:{get:()=>"application/json"},json:async()=>({ok:true,data:[{name:"FM mẫu 1",url:"https://radio.example.org/one",codec:"MP3"},{name:"FM mẫu 2",url:"https://radio.example.org/two",codec:"AAC"}]})});</script>'+html)
 page.wait_for_timeout(400)
 assert page.locator('#radioSelect option').count()==6
 page.evaluate('()=>{music.playRadio=async s=>{music.stop();music.kind="radio";music.station=s.name;music.changed("Đang nghe "+s.name)}}')
 page.locator('#radioSelect').select_option('2');assert page.evaluate('music.station==="FM mẫu 2"');assert 'FM mẫu 2' in page.locator('#musicStatus').inner_text()
 page.locator('#trackSelect').select_option('1');page.wait_for_timeout(200);assert page.evaluate('music.kind==="music"');assert page.locator('#radioSelect').input_value()==''
 page.locator('#musicStop').click();assert page.evaluate('music.kind==="off"');print('PASS: main-screen FM catalogue, station selection and switching to music (mocked feed and radio playback)')
 b.close()
