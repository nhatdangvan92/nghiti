// Cloudflare Pages same-origin proxy. No credentials/secret required; no open proxy.
const allowed={events:'GET',bulletins:'GET',radio:'GET',chat:'POST',report:'POST',feedback:'POST',social:'POST',growth:'POST'};
const fail=(status,error)=>new Response(JSON.stringify({error}),{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'}});
export async function onRequest({request,env}){
 const u=new URL(request.url),name=u.pathname.slice('/api/'.length),method=request.method;
 if(!Object.hasOwn(allowed,name))return fail(404,'Không tìm thấy.');
 if(allowed[name]!==method)return fail(405,'Phương thức không hợp lệ.');
 const origin=request.headers.get('Origin');
 if(origin&&origin!==u.origin)return fail(403,'Nguồn yêu cầu không hợp lệ.');
 if(method==='POST'&&request.headers.get('Sec-Fetch-Site')==='cross-site')return fail(403,'Nguồn yêu cầu không hợp lệ.');
 try{
  const base=new URL(env.RENDER_BACKEND_URL||'https://nghiti.onrender.com');
  if(base.protocol!=='https:'||base.username||base.password||base.pathname!=='/'||base.search||base.hash||base.origin===u.origin)return fail(503,'Cấu hình máy chủ chưa hợp lệ.');
  const target=new URL(u.pathname+u.search,base),headers=new Headers();
  for(const k of ['Cookie','Accept','Content-Type','Last-Event-ID']){const v=request.headers.get(k);if(v)headers.set(k,v)}
  if(method==='POST')headers.set('Origin',base.origin);
  let body;
  if(method==='POST'){
   if(!String(headers.get('Content-Type')).startsWith('application/json'))return fail(415,'Yêu cầu JSON.');
   if(Number(request.headers.get('Content-Length'))>4096)return fail(413,'Dữ liệu quá dài.');
   const reader=request.body?.getReader(),chunks=[];let n=0;
   if(reader){for(;;){const {done,value}=await reader.read();if(done)break;n+=value.byteLength;if(n>4096){await reader.cancel();return fail(413,'Dữ liệu quá dài.')}chunks.push(value)}}
   body=new Uint8Array(n);let pos=0;for(const v of chunks){body.set(v,pos);pos+=v.byteLength}
  }
  const upstream=await fetch(target,{method,headers,body,redirect:'manual',signal:request.signal,cf:{cacheEverything:false,cacheTtl:0}});
  const type=upstream.headers.get('Content-Type')||'';
  if(!(type.includes('application/json')||(name==='events'&&type.includes('text/event-stream')))){
   void upstream.body?.cancel().catch(()=>{});return fail(503,'Máy chủ đang khởi động. Bạn vẫn có thể nghỉ tí.');
  }
  const out=new Headers({'Content-Type':type,'Cache-Control':'no-store, no-transform','X-Content-Type-Options':'nosniff'});
  const cookie=upstream.headers.get('Set-Cookie');if(cookie)out.set('Set-Cookie',cookie);
  return new Response(upstream.body,{status:upstream.status,headers:out});
 }catch{return fail(503,'Chưa kết nối được máy chủ. Thử lại sau.');}
}
