const recipients=['sennan.mirzeyev@gmail.com','sinanmirzeyev4@gmail.com']
const schema=[
 'CREATE TABLE IF NOT EXISTS items(id TEXT PRIMARY KEY,kind TEXT,data TEXT,pub INTEGER,updated INTEGER)',
 'CREATE TABLE IF NOT EXISTS inbox(id TEXT PRIMARY KEY,created TEXT,data TEXT,state TEXT,note TEXT,mail0 TEXT,mail1 TEXT)',
 'CREATE TABLE IF NOT EXISTS visits(day TEXT, country TEXT,device TEXT,page TEXT,views INTEGER,people INTEGER,PRIMARY KEY(day,country,device,page))',
 'CREATE TABLE IF NOT EXISTS media(id TEXT PRIMARY KEY,mime TEXT,bytes BLOB)'
]
let ready
const result=(body,status=200)=>Response.json(body,{status,headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}})
async function send(db,e,id){
 const row=await db.prepare('SELECT * FROM inbox WHERE id=?').bind(id).first()
 if(!row)return
 const m=JSON.parse(row.data)
 await Promise.all(recipients.map(async(email,i)=>{
  const field='mail'+i
  const q=(sql,...params)=>db.prepare(sql).bind(...params).run()
  const claim=await q('UPDATE inbox SET '+field+"='sending' WHERE id=? AND "+field+" IN ('pending','failed')",id)
  if(!claim.meta.changes)return
  let ok=false
  try{
   const r=await fetch('https://api.brevo.com/v3/smtp/email',{method:'POST',
    signal:AbortSignal.timeout(9000),headers:{'api-key':e.BREVO_KEY,'Content-Type':'application/json'},
    body:JSON.stringify({sender:{email:e.FROM_EMAIL,name:'Portfolio'},to:[{email}],replyTo:{email:m.email},
     subject:'Portfolio · '+m.topic+' · '+m.subject,
     textContent:[m.name,m.email,m.phone,m.company,m.topic,m.subject,m.message].filter(Boolean).join('\n\n')})})
   ok=r.ok
  }catch{}
  await q('UPDATE inbox SET '+field+'=? WHERE id=?',ok?'accepted':'failed',id)
 }))
}
async function handle({request:r,env:e,waitUntil}){
 const url=new URL(r.url), db=e.DB
 if(!db)return result({error:'DB'},503)
 if(!ready)ready=db.batch(schema.map(s=>db.prepare(s))).catch(err=>{ready=null;throw err})
 await ready
 const query=(sql,...p)=>p.length?db.prepare(sql).bind(...p):db.prepare(sql)
 const rows=async(...a)=>(await query(...a).all()).results
 if(r.method==='GET'){
  const key=url.searchParams.get('image')
  if(key){
   const f=await query('SELECT * FROM media WHERE id=?',key).first()
   return f?new Response(f.bytes,{headers:{'Content-Type':f.mime,'X-Content-Type-Options':'nosniff'}}):new Response(null,{status:404})
  }
  return result({items:await rows('SELECT * FROM items WHERE pub!=0 ORDER BY updated DESC'),site:e.TURNSTILE_SITE_KEY||'',enabled:!!(e.TURNSTILE_SECRET&&e.BREVO_KEY&&e.FROM_EMAIL&&e.TURNSTILE_SITE_KEY)})
 }
 if(r.method!=='POST'||r.headers.get('origin')!==url.origin)return result({},403)
 const admin=e.ADMIN_KEY?.length>=32 && r.headers.get('Authorization')==='Bearer '+e.ADMIN_KEY
 const limit=admin?1500000:16000
 if(Number(r.headers.get('content-length')||0)>limit)return result({},413)
 if(admin&&url.search==='?upload'){
  const mime=r.headers.get('content-type')
  const bytes=await r.arrayBuffer()
  if(!['image/png','image/jpeg','image/webp'].includes(mime)||bytes.byteLength>limit)return result({},400)
  const key=crypto.randomUUID()
  await query('INSERT INTO media VALUES(?,?,?)',key,mime,bytes).run()
  return result({path:'/api?image='+key})
 }
 if(!r.headers.get('content-type')?.startsWith('application/json'))return result({},400)
 const raw=await r.text()
 if(raw.length>limit)return result({},413)
 const {op,id,data,token}=JSON.parse(raw)
 const clean=(v,n)=>typeof v==='string'&&v.trim().length<=n?v.trim():''
 if(op==='view'){
  const day=new Date().toISOString().slice(0,10)
  const device=/android|iphone|mobile/i.test(r.headers.get('user-agent'))?'Mobil':'Desktop'
  const page=['az','en','blog','cv'].includes(data.page)?data.page:'az'
  await query('INSERT INTO visits VALUES(?,?,?,?,1,?) ON CONFLICT DO UPDATE SET views=views+1,people=people+excluded.people',day,r.cf?.country||'--',device,page,data.first?1:0).run()
  return result({})
 }
 if(op==='contact'){
  if(!e.TURNSTILE_SECRET||!e.BREVO_KEY||!e.FROM_EMAIL||!e.TURNSTILE_SITE_KEY)return result({},503)
  const m={}
  for(const [k,n] of Object.entries({name:100,email:254,phone:40,company:150,topic:80,subject:150,message:4000})){
   m[k]=clean(data[k],n)
   if((!m[k]&&!['company','phone'].includes(k))||(k!=='message'&&/[\r\n]/.test(m[k])))return result({},400)
  }
  if(!/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(m.email)||!token)return result({},400)
  const check=await (await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({secret:e.TURNSTILE_SECRET,response:token})})).json()
  if(!check.success||check.hostname!==url.hostname||check.action!=='contact')return result({},403)
  const key=crypto.randomUUID()
  await query("INSERT INTO inbox VALUES(?,?,?,'Yeni','','pending','pending')",key,new Date().toISOString(),JSON.stringify(m)).run()
  if(e.TELEGRAM_TOKEN&&e.TELEGRAM_CHAT)waitUntil(fetch('https://api.telegram.org/bot'+e.TELEGRAM_TOKEN+'/sendMessage',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({chat_id:e.TELEGRAM_CHAT,text:'Yeni müraciət · '+url.origin+'/admin/'})}).catch(()=>{}))
  try{await send(db,e,key)}catch{}
  return result({saved:true})
 }
 if(!admin)return result({},401)
 switch(op){
  case 'list':return result({items:await rows('SELECT * FROM items ORDER BY updated DESC'),inbox:await rows('SELECT * FROM inbox ORDER BY created DESC'),visits:await rows("SELECT * FROM visits WHERE day>=date('now','-29 days') ORDER BY day DESC"),recipients,missing:['BREVO_KEY','FROM_EMAIL','TURNSTILE_SECRET','TURNSTILE_SITE_KEY'].filter(k=>!e[k])})
  case 'retry':await send(db,e,id);break
  case 'update':await query('UPDATE inbox SET state=?,note=? WHERE id=?',clean(data.state,40),clean(data.note,3000),id).run();break
  case 'delete':await query('DELETE FROM inbox WHERE id=?',id).run();break
  case 'save':
   if(!/^[a-z0-9-]{1,80}$/.test(id)||!['profile','project','blog','cert','experience','settings'].includes(data.kind)||![0,1,-1].includes(data.pub)||raw.length>95000)return result({},400)
   await query('INSERT OR REPLACE INTO items VALUES(?,?,?,?,?)',id,data.kind,JSON.stringify(data.pub===-1?{}:data.fields),data.pub,Date.now()).run();break
  default:return result({},400)
 }
 return result({ok:true})
}
export async function onRequest(ctx){
 try{return await handle(ctx)}catch{return result({error:'Request failed'},500)}
}
