'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os'),path=require('node:path'),{spawn}=require('node:child_process');
(async()=>{
 const {onRequest}=await import('./functions/api/[[path]].js');const nativeFetch=global.fetch;
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'nghiti553-')),port=18553,real='http://127.0.0.1:'+port,backend='https://127.0.0.1:'+port,front='https://nghiti-break.pages.dev',child=spawn(process.execPath,['server.cjs'],{env:{...process.env,PORT:String(port),NODE_ENV:'production',ENABLE_BOT:'0',DATA_DIR:dir},stdio:'ignore'});
 const call=(p,opts={})=>onRequest({request:new Request(front+p,opts),env:{RENDER_BACKEND_URL:backend}});
 let reader;try{
  for(let i=0;i<50;i++){try{if((await nativeFetch(real+'/healthz')).ok)break}catch{}await new Promise(r=>setTimeout(r,100))}
  global.fetch=async()=>new Response('<html>Application loading</html>',{headers:{'Content-Type':'text/html'}});
  assert.equal((await call('/api/events?room=office')).status,503);
  global.fetch=(url,opts)=>nativeFetch(String(url).replace(backend,real),opts);
  assert.equal((await call('/api/unknown')).status,404);assert.equal((await call('/api/chat')).status,405);
  const post=(p,obj,headers={})=>call(p,{method:'POST',headers:{'Content-Type':'application/json',Origin:front,...headers},body:JSON.stringify(obj)});
  assert.equal((await post('/api/feedback',{rating:5,text:''},{Origin:'https://evil.example'})).status,403);
  assert.equal((await post('/api/feedback',{rating:5,text:'x'.repeat(4100)})).status,413);
  let s=await call('/api/events?room=rain');assert.equal(s.status,200);assert.match(s.headers.get('Content-Type'),/text\/event-stream/);assert.match(s.headers.get('Cache-Control'),/no-store/);let cookie=s.headers.get('Set-Cookie');assert.match(cookie,/HttpOnly/);assert.match(cookie,/Secure/);cookie=cookie.split(';')[0];reader=s.body.getReader();let text='';while(!text.includes('event: welcome')){let c=await reader.read();assert(!c.done);text+=Buffer.from(c.value).toString()}assert.match(text,/event: welcome/);
  assert.equal((await post('/api/chat',{room:'rain',text:'Xin chao'},{Cookie:cookie})).status,200);let message='';while(!message.includes('Xin chao')){let c=await reader.read();assert(!c.done);message+=Buffer.from(c.value).toString()}assert.match(message,/Xin chao/);
  assert.equal((await post('/api/feedback',{rating:5,text:'Tot'},{Cookie:cookie})).status,200);assert.equal((await post('/api/feedback',{rating:5,text:'Tot'})).status,401);
  console.log('PASS: Pages proxy cold-start HTML→503, route/method/origin/body checks, real HTTP SSE cookie/chat/feedback streaming (local upstream)');
 }finally{if(reader)await reader.cancel().catch(()=>{});global.fetch=nativeFetch;child.kill();fs.rmSync(dir,{recursive:true,force:true})}
})().catch(e=>{console.error(e);process.exitCode=1});
