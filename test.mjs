import {DatabaseSync} from 'node:sqlite'
import assert from 'node:assert/strict'
import {onRequest} from './functions/api.js'
const sql=new DatabaseSync(':memory:')
const DB={batch:async a=>a.map(q=>q.run()),prepare(s){
 const q=sql.prepare(s)
 let args=[]
 return {bind(...a){args=a;return this},run(){return {meta:q.run(...args)}},first(){return q.get(...args)},all(){return {results:q.all(...args)}}}
}}
const env={DB,ADMIN_KEY:'a'.repeat(40),FROM_EMAIL:'test@example.com',BREVO_KEY:'dummy',TURNSTILE_SECRET:'s',TURNSTILE_SITE_KEY:'k'}
const sent=[]
global.fetch=async (url,o)=>{
 if(url.includes('siteverify'))return Response.json({hostname:'test.local',action:'contact',success:JSON.parse(o.body).response==='ok'})
 sent.push(JSON.parse(o.body).to[0].email)
 return new Response('',{status:sent.length===2?500:201})
}
const call=(body,admin=false)=>onRequest({env,request:new Request('https://test.local/api',body?{method:'POST',headers:{origin:'https://test.local','content-type':'application/json',authorization:admin?'Bearer '+env.ADMIN_KEY:''},body:JSON.stringify(body)}:{})})
const admin=async body=>(await call(body,true)).json()
const list=()=>admin({op:'list'})
assert.equal((await call({op:'list'})).status,401)
const form={op:'contact',token:'bad',data:{name:'A',email:'test@example.com',message:'hello',subject:'test',topic:'Other'}}
assert.equal((await call(form)).status,403)
form.token='ok'
assert.equal((await call(form)).status,200)
let row=(await list()).inbox[0]
assert.deepEqual([row.mail0,row.mail1],['accepted','failed'])
await admin({op:'retry',id:row.id})
await admin({op:'retry',id:row.id})
assert.deepEqual(sent,['sennan.mirzeyev@gmail.com','sinanmirzeyev4@gmail.com','sinanmirzeyev4@gmail.com'])
await admin({op:'update',id:row.id,data:{state:'Arxiv',note:'private'}})
assert.equal((await list()).inbox[0].state,'Arxiv')
for(const pub of [0,1,-1]){
 await admin({op:'save',id:'blog-a',data:{kind:'blog',pub,fields:{title:'Test'}}})
 const publicData=await (await call()).json()
 assert.equal(publicData.items.filter(x=>x.pub===1).length,pub===1?1:0);if(pub!==1)assert.ok(!JSON.stringify(publicData).includes('Test'))
 assert.ok(!JSON.stringify(publicData).includes('private'))
}
for(let i=0;i<2;i++)await call({op:'view',data:{page:'az',first:!i}})
assert.equal((await list()).visits[0].views,2)
await admin({op:'delete',id:row.id})
assert.equal((await list()).inbox.length,0)
console.log('OK | inbox, access, Turnstile, two recipients, partial retry, analytics, drafts')
