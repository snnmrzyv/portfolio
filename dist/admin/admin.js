'use strict'
let key='',db,list,tab='dashboard'
const work=$('#work'),msg=$('#msg')
const pages={dashboard:'İcmal',analytics:'Analitika',inbox:'Müraciətlər',blog:'Bloq',project:'Layihələr',experience:'Təcrübə',cert:'Sənədlər',profile:'Profil',cv:'CV generatoru',settings:'Ayarlar'}
const labels={name:'Ad və soyad',bio:'Qısa təqdimat',story:'Haqqımda',city:'Şəhər',degree:'İxtisas',uni:'Universitet',email:'E-mail',phone:'Telefon',linkedin:'LinkedIn',github:'GitHub',title:'Başlıq',status:'Status',lead:'Təsvir',problem:'Problem',solution:'Həll',tech:'Texnologiyalar',role:'Vəzifə',result:'Nəticə',link:'Keçid',image:'Şəkil',repo:'GitHub URL',category:'Kateqoriya',body:'Mətn',type:'Növ',group:'Bölmə',angle:'Dönmə',color:'Vurğu rəngi',count:'İlk görünən layihə sayı'}
const choices={category:{web:'Veb',ai:'AI','web ai':'Veb + AI',tools:'Alətlər'},type:{certificate:'Sertifikat',diploma:'Diplom',thanks:'Təşəkkürnamə'},group:{0:'Liderlik',1:'Təlim və könüllülük'},angle:{0:'0°',90:'90°','-90':'-90°'}}
const note=s=>msg.textContent=s
async function api(op,id,data,file){
 const r=await fetch(file?'/api?upload':'/api',{method:'POST',headers:{Authorization:'Bearer '+key,'Content-Type':file?file.type:'application/json'},body:file||JSON.stringify({op,id,data})})
 if(!r.ok)throw Error(({401:'Admin açarını yoxlayın.',503:'DB bağlantısı qurulmayıb.',413:'Fayl çox böyükdür.'})[r.status]||'Əməliyyat alınmadı · '+r.status)
 return r.json()
}
window.onunhandledrejection=e=>note(e.reason.message)
async function load(message=''){
 db=await api('list')
 list=merge(db.items).filter(x=>x.pub!==-1)
 $('#login').hidden=true;$('main').hidden=false;render(tab);note(message)
}
$('#login').onsubmit=async e=>{e.preventDefault();key=$('#login input').value;$('#login').reset();await load()}
function panel(parent=work){
 const n=el('div','','sheet');parent.append(n);return n
}
function render(k){
 tab=k;note('');work.replaceChildren(el('h2',pages[k]));$('aside').replaceChildren()
 for(const [id,name] of Object.entries(pages))$('aside').append(act(name,()=>render(id),id===k?'active':''))
 $('aside').append(act('Yenilə',()=>load(),''),act('Çıxış',()=>location.reload(),''))
 const incoming=db.inbox.filter(x=>x.state==='Yeni')
 if(k==='dashboard'){
  const box=panel();box.append(el('small','SON 30 GÜN · UTC'),el('h2',db.visits.reduce((s,x)=>s+(['az','en'].includes(x.page)?x.views:0),0)+' baxış'),act(incoming.length+' yeni müraciət',()=>render('inbox'),'btn primary'),act('Məqalə yaz',()=>render('blog')))
  if(db.missing.length)box.append(el('p','Formanı aktivləşdirmək üçün çatışmır — '+db.missing.join(', ')))
  box.append(el('p','Bildirişlər · '+db.recipients.join(' / ')))
  work.append(el('h3','Son müraciətlər'))
  for(const row of db.inbox.slice(0,5))panel().append(el('strong',JSON.parse(row.data).subject),el('p',row.created.slice(0,10)+' · '+row.state))
  return
 }
 if(k==='analytics'){
  work.append(el('p','Son 30 gün · UTC · Gündəlik unikal brauzerlər təxminidir. Bloq və CV rəqəmləri kliklərdir.'))
  for(const [title,col] of [['Baxışlar','day'],['Gündəlik brauzerlər','people'],['Ölkə','country'],['Cihaz','device'],['Səhifə və əməl','page']]){
   const p=panel(),map=new Map()
   p.append(el('strong',title))
   for(const x of db.visits){
    if(!['az','en'].includes(x.page)&&col!=='page')continue
    const a=col==='people'?x.day:x[col];map.set(a,(map.get(a)||0)+(col==='people'?x.people:x.views))
   }
   for(const [a,count] of map){const bar=el('meter');bar.max=Math.max(1,...map.values());bar.value=count;p.append(el('p',a+' · '+count),bar)}
  }return
 }
 if(k==='inbox')return inbox()
 if(k==='cv'){
  const p=panel();p.append(el('p','CV üçün bölmələri seçin. Çap pəncərəsində PDF kimi saxlayın.'))
  const copy=structuredClone(list)
  for(const e of [false,true])p.append(act(e?'EN · PDF':'AZ · PDF',()=>printCV(copy,e),'btn primary'))
  for(const x of copy.filter(x=>['experience','cert','project'].includes(x.kind)&&x.pub===1)){
   const l=el('label'),c=el('input');c.type='checkbox';c.checked=x.fields.cv!==false;c.onchange=()=>x.fields.cv=c.checked
   l.append(c,' '+x.fields.title);p.append(el('br'),l)
  }return
 }
 const records=list.filter(x=>x.kind===k)
 if(['settings','profile'].includes(k))return edit(records[0])
 panel().append(act('+ Əlavə et',()=>edit({kind:k,id:k+'-'+crypto.randomUUID(),fields:{},pub:1}),'btn primary'))
 for(const x of records.reverse()){
  const p=panel();p.classList.add('row')
  p.append(el('strong',x.fields.title),el('small',x.pub?'Yayımda':'Qaralama'),act('Redaktə',()=>edit(x)),act('Sil',async()=>{
   if(confirm('Siyahıdan silinsin?')){await api('save',x.id,{kind:k,pub:-1,fields:{}});await load('Silindi')}
  }))
 }
}
function select(options){
 const s=el('select');for(const [k,v] of Object.entries(options))s.add(new Option(v,k));return s
}
function edit(x){
 const k=x.kind
 work.replaceChildren(el('h2',pages[k]))
 const p=panel(),form=el('form','','fields')
 p.append(form)
 const keys=k==='blog'?['title','titleEn','body','bodyEn','image']:Object.keys(seed.find(a=>a.kind===k).fields)
 for(const name of keys){
  const prop=name.replace(/En$/,''),area=['lead','body','story','result','solution','problem','bio'].includes(prop)
  const l=el('label',labels[prop]+(name!==prop?' · EN':keys.includes(name+'En')?' · AZ':''),area||name==='image'?'wide':'')
  const n=choices[prop]?select(choices[prop]):el(area?'textarea':'input')
  if(prop==='color')n.type='color'
  if(prop==='count'){n.type='number';n.min=1;n.max=100}
  if(prop==='email')n.type='email'
  if(['link','repo','github','linkedin'].includes(prop))n.pattern='https://.*'
  n.name=name;n.value=x.fields[name]??n.value
  n.required=['title','body','name','email','phone','count'].includes(name)||(k==='cert'&&name==='image')
  if(prop==='body')n.rows=12
  l.append(n);form.append(l)
  if(name==='image'){
   const file=el('input');file.type='file';file.accept='image/png,image/jpeg,image/webp'
   file.onchange=async()=>{
    const f=file.files[0];if(!f)return
    if(f.size>1500000)return note('Maksimum 1,5 MB')
    submit.disabled=true
    try{n.value=(await api(null,null,null,f)).path;note('Şəkil yükləndi. Dəyişikliyi saxlayın.')}finally{submit.disabled=false}
   }
   l.append(el('small','Açıq şəkil · PNG, JPEG, WebP · 1,5 MB'),file)
  }
 }
 const state=select({1:'Yayımla',0:'Qaralama'});state.value=x.pub
 if(k==='blog')form.append(state)
 const submit=el('button','Saxla','btn primary');form.append(submit,act('Geri',()=>render(k)))
 form.onsubmit=async e=>{
  e.preventDefault();submit.disabled=true
  try{await api('save',x.id,{kind:k,fields:Object.fromEntries(new FormData(form)),pub:Number(state.value)});await load('Saxlanıldı')}finally{submit.disabled=false}
 }
 window.scrollTo(0,0)
}
function inbox(){
 const top=panel(),q=el('input'),rows=el('div')
 q.placeholder='Ad, e-poçt və ya mövzu ilə axtar'
 const opts=['Yeni','Baxılır','Cavablandırılıb','Arxiv'],toMap=a=>Object.fromEntries(a.map(v=>[v,v]))
 const filter=select({'':'Bütün statuslar',...toMap(opts)}),cat=select({'':'Bütün mövzular',...toMap(db.inbox.map(x=>JSON.parse(x.data).topic))})
 top.append(q,filter,cat,act('CSV yüklə',()=>csv(matches())))
 work.append(rows)
 function matches(){return db.inbox.filter(x=>(!filter.value||filter.value===x.state)&&(!cat.value||cat.value===JSON.parse(x.data).topic)&&x.data.toLowerCase().includes(q.value.toLowerCase()))}
 function draw(){
  rows.replaceChildren(el('p',matches().length+' müraciət'))
  for(const x of matches()){
   const d=JSON.parse(x.data),p=panel(rows),a=el('details'),s=select(toMap(opts)),n=el('textarea')
   s.value=x.state;n.value=x.note;n.placeholder='Şəxsi qeyd';n.maxLength=3000
   a.append(el('summary',x.state+' · '+d.name+' — '+d.subject),el('small',new Date(x.created).toLocaleString()+' · '+d.topic),el('p',[d.email,d.phone,d.company,d.message].filter(Boolean).join('\n')))
   db.recipients.forEach((email,i)=>a.append(el('small',email+' · '+({accepted:'Servis qəbul etdi',failed:'Xəta',pending:'Gözləyir',sending:'Göndərilir'})[x['mail'+i]])))
   const reply=el('a','Cavab yaz','btn');reply.href='mailto:'+encodeURIComponent(d.email)+'?subject='+encodeURIComponent('Re: '+d.subject)
   a.append(reply)
   if([x.mail0,x.mail1].some(t=>['failed','pending'].includes(t)))a.append(act('Yenidən göndər',async()=>{await api('retry',x.id);await load()}))
   a.append(s,n,act('Saxla',async()=>{await api('update',x.id,{state:s.value,note:n.value});await load('Saxlanıldı')}),act('Sil',async()=>{if(confirm('Müraciət birdəfəlik silinsin?')){await api('delete',x.id);await load()}}))
   p.append(a)
  }
 }
 q.oninput=filter.onchange=cat.onchange=draw;draw()
}
function csv(rows){
 const fields=['name','email','phone','company','topic','subject','message','created','state','note']
 const escapeCell=v=>'"'+String(v||'').replace(/^([\s]*[=+@-])/,"'$1").replaceAll('"','""')+'"'
 const values=rows.map(x=>fields.map(k=>escapeCell(({...x,...JSON.parse(x.data)})[k])).join(','))
 const a=el('a');a.href=URL.createObjectURL(new Blob(['\uFEFF'+[fields.join(','),...values].join('\r\n')],{type:'text/csv'}));a.download='inbox.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)
}
