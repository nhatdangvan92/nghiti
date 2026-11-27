'use strict';
const assert=require('node:assert/strict');
const {policy,reply,createChatAI}=require('./chat-ai.cjs');
(async()=>{
assert.equal(policy(1).chance,1);assert.equal(policy(6).chance,0);assert.equal(policy(11).idle,Infinity);
let moderate=s=>!s.includes('0987654321'),calls=0;
const mock=async(u,o)=>{calls++;let b=JSON.parse(o.body);assert.equal(b.store,false);assert(!b.input.includes('private-id'));assert.match(b.instructions,/không giả làm người thật/);return new Response(JSON.stringify({output:[{content:[{type:'output_text',text:'Deadline nhiều thật, nghỉ một ngụm nhé!'}]}]}))};
let env={OPENAI_API_KEY:'mock',OPENAI_MODEL:'mock',AI_DAILY_LIMIT:'1'};
assert.match(await reply({text:'deadline dí quá',context:[],style:'nhẹ nhàng',moderate,cloudAllowed:false,env,fetcher:mock,random:()=>0}),/Deadline/);assert.equal(calls,0);
assert.match(await reply({text:'Bạn là AI hay người thật?',context:[],moderate,cloudAllowed:false,random:()=>0}),/đồng nghiệp ảo/);
let clock=1000000,people=1,tasks=[],output=[],history=new Map([['office',[]],['quiet',[]]]);
let ai=createChatAI({rooms:['office','quiet'],history,counts:()=>({rooms:{office:people,quiet:1}}),publish:(r,m)=>{output.push(m);ai.noteBot(r)},makeMessage:(text,url,kind)=>({text,kind,uid:'nghiti-bot',bot:true}),moderate,env,random:()=>0,now:()=>clock,delay:fn=>{tasks.push(fn)},fetcher:mock});
function msg(id,text,allow,r='office'){const m={id,text,uid:'private-id',name:'private-id'};history.get(r).push(m);ai.human(r,m,allow)}
msg('a','không đồng ý',false);assert.equal(tasks.length,0);msg('b','deadline dí quá',true);assert.equal(tasks.length,1);await tasks.shift()();assert.equal(calls,1);assert.equal(output.length,1);assert(output[0].bot);assert.equal(output[0].kind,'conversation');
clock+=1000;msg('c','hello',true);assert.equal(tasks.length,0);clock+=30000;msg('d','cà phê',true);await tasks.shift()();assert.equal(calls,1);assert.equal(output.length,2); // budget fallback
clock+=50000;msg('e','hello',true);people=11;await tasks.shift()();assert.equal(output.length,2);msg('q','hello',true,'quiet');assert.equal(tasks.length,0);
people=1;clock+=200000;assert(ai.idle('office'));assert(!ai.idle('quiet'));
const bad=await reply({text:'hello',context:[],style:'test',moderate,env,cloudAllowed:true,fetcher:async()=>new Response(JSON.stringify({output:[{content:[{type:'output_text',text:'0987654321'}]}]})),random:()=>0});assert.match(bad,/Chào/);
console.log('PASS: adaptive scheduling, quiet/crowded rooms, opt-out, cooldown, budget, marked replies, mock API and output filter');
})().catch(e=>{console.error(e);process.exitCode=1});
