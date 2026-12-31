const $=s=>document.querySelector(s)
function el(tag,text='',cls=''){
 const n=document.createElement(tag);n.textContent=text;n.className=cls;return n
}
function act(label,fn,cls='btn'){
 const b=el('button',label,cls);b.type='button';b.onclick=fn;return b
}
function safe(s){
 return /^https:\/\//i.test(s)||/^\/(assets\/|api\?image=)/.test(s)?s:''
}
function merge(list){
 const map=new Map(seed.map(i=>[i.id,i]))
 for(const row of list)map.set(row.id,{...row,fields:JSON.parse(row.data)})
 return [...map.values()]
}
function printCV(list,en){
 const w=window.open('','_blank')
 if(!w)return alert('Allow pop-ups')
 const d=w.document
 d.documentElement.lang=en?'en':'az'
 const field=(f,k)=>f[k+(en?'En':'')]||f[k]||''
 const p=list.find(i=>i.kind==='profile').fields
 d.title=field(p,'name')+' CV'
 d.head.append(el('style','@page{size:A4;margin:16mm}body{font:11pt/1.45 Arial;color:#152135;max-width:760px;margin:auto}h1{font-size:25pt;margin-bottom:0}h2{font-size:14pt;border-bottom:1px solid #bbc;color:#164dcc;break-after:avoid}article{break-inside:avoid;margin-bottom:12px}p{margin:4px 0}'))
 d.body.append(el('h1',d.title.slice(0,-3)),el('p',[field(p,'city'),p.phone,p.email].join(' · ')),el('p',p.github+' · '+p.linkedin),el('p',field(p,'bio')),el('h2',en?'Education':'Təhsil'),el('p',field(p,'uni')+' · '+field(p,'degree')+' · 2023–2027'))
 for(const [k,az,eng] of [['experience','Təcrübə','Experience'],['project','Layihələr','Projects'],['cert','Sənədlər','Credentials']]){
  const entries=list.filter(i=>i.kind===k&&i.pub===1&&i.fields.cv!==false)
  if(!entries.length)continue
  d.body.append(el('h2',en?eng:az))
  for(const {fields:f} of entries){
   const a=el('article')
   a.append(el('strong',[field(f,'title'),field(f,'role')].filter(Boolean).join(' · ')),el('p',field(f,'result')||field(f,'lead')))
   d.body.append(a)
  }
 }
 for(const [i,title] of (en?["Skills","Awards"]:["Bacarıqlar","Mükafatlar"]).entries()){d.body.append(el("h2",title));for(const line of cvdata[Number(en)][i])d.body.append(el("p",line))}
 w.focus();w.print()
}
