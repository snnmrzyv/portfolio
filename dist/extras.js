;(async()=>{
 const src=new URL('portfolio.js',document.currentScript.src)
 const en=document.documentElement.lang==='en', t=(a,b)=>en?b:a
 const field=(f,k)=>f[k+(en?'En':'')]||f[k]||''
 const each=(s,fn)=>document.querySelectorAll(s).forEach(fn)
 const set=(n,v)=>{if(n)n.textContent=v}
 const post=data=>fetch('/api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
 function track(page){
  if(navigator.doNotTrack==='1')return
  const day=new Date().toISOString().slice(0,10)
  post({op:'view',data:{page,first:readPref('seen')!==day}}).catch(()=>{})
  remember('seen',day)
 }
 const baseCard=$('.project').cloneNode(true),baseDialog=$('#supautism').cloneNode(true)
 const baseDoc=$('.document').cloneNode(true)
 const roles=[$('#experience-0'),$('#experience-1')].flatMap(n=>[...n.children])
 function change({kind,id,pub,fields:f}){
  const v=k=>field(f,k)
  if(kind==='settings'){
   if(/^#[0-9a-f]{6}$/i.test(f.color)&&f.color!=='#215ef5')root.style.setProperty('--blue',f.color)
   window.firstCount=Math.max(1,Number(f.count)||6)
  }
  if(kind==='profile'){
   set($('.brand span'),v('name'));set($('.intro>p'),v('bio'))
   for(const [s,k] of [['.edu strong','uni'],['.edu p','degree']])set($(s),v(k))
   each('.story>p',n=>n.remove())
   v('story').split('\n').forEach((a,i)=>$('.story').insertBefore(el('p',a,i?'':'summary'),$('.story .edu')))
   each('.brand, .location,footer>span',n=>{
    if(n.lastChild.nodeType===3)n.lastChild.nodeValue=n.matches('.brand')?v('name'):v('city')
   })
   each('.direct a',a=>{
    const mail=a.href.startsWith('mailto:')
    a.href=mail?'mailto:'+f.email:'tel:'+f.phone
    a.lastChild.nodeValue=mail?f.email:f.phone
   })
   each('.links a,.socials a',a=>{if(!a.matches('.cv'))a.href=safe(a.textContent.includes('LinkedIn')?f.linkedin:f.github)||'#contact'})
  }
  if(kind==='experience'){
   roles[Number(id.split('-')[1])]?.remove()
   if(pub<1)return
   const li=el('li'),box=el('div')
   box.append(el('strong',v('role')),el('p',v('lead')))
   li.append(el('h3',v('title')),box);$('#experience-'+Number(f.group)).prepend(li)
  }
  if(kind==='blog'&&pub===1){
   const d=el('details')
   d.append(el('summary',v('title')),el('small',new Date(arguments[0].updated).toLocaleDateString(en?'en-GB':'az-AZ')))
   if(safe(f.image)){const img=el('img');img.src=f.image;d.append(img)}
   d.append(el('p',v('body')))
   d.ontoggle=()=>{if(d.open)track('blog')}
   $('#posts').prepend(d)
  }
  if(kind==='cert'){
   const no=id.slice(5)
   $('.document[data-number="'+no+'"]')?.remove()
   if(pub<1)return
   const b=baseDoc.cloneNode(true),img=b.querySelector('img')
   b.dataset.number=no;b.dataset.type=f.type;img.src=safe(f.image);img.className='turn'+f.angle
   set(b.querySelector('strong'),v('title'));set(b.querySelector('.doc-desc'),v('lead'))
   set(b.querySelector('.doc-kind'),$('[data-kind="'+f.type+'"]').firstChild.textContent)
   $('.doc-grid').prepend(b)
  }
  if(kind!=='project')return
  const old=$('[data-case="'+id+'"]')?.closest('article'),dialog=document.getElementById(id)
  if(pub<1){old?.remove();dialog?.remove();return}
  const c=old||baseCard.cloneNode(true),d=dialog||baseDialog.cloneNode(true)
  const btn=c.querySelector('button'),cover=c.querySelector('.cover')
  btn.dataset.case=id;set(btn,v('title'));set(c.querySelector('p'),v('lead'))
  if(!old||cover.querySelector('img').getAttribute('src').replace(/^\.*\//,'/')!==f.image){
   cover.className='cover branded'
   cover.querySelector('img').src=safe(f.image)||'/assets/tickets.svg'
  }
  c.dataset.tags=f.category+(f.repo?' github':'')
  c.dataset.terms=Object.values(f).join(' ')
  for(const n of [c,d])set(n.querySelector('.status'),v('status'))
  d.id=id;d.setAttribute('aria-labelledby','title-'+id)
  const title=d.querySelector('h2');title.id='title-'+id;set(title,v('title'))
  const actions=d.querySelector('.case-actions')
  if(!dialog){
   d.querySelectorAll('.case-body>p:not(.copy-state),blockquote,figure,.case-actions a').forEach(n=>n.remove())
  }else{
   const initial=seed.find(x=>x.id===id)?.fields
   actions.querySelectorAll('a').forEach(n=>{if(n.href===initial?.link||n.href===initial?.repo)n.remove()})
  }
  for(const [link,label] of [[f.repo,'GitHub'],[f.link,t('Layihəyə bax','Open project')]])if(safe(link)){
   const a=el('a',label,'btn');a.href=link;a.target='_blank';a.rel='noopener';actions.prepend(a)
  }
  const dl=d.querySelector('dl');dl.replaceChildren()
  for(const [k,label] of Object.entries({problem:'Problem',solution:t('Həll','Solution'),tech:t('Texnologiyalar','Technology'),role:t('Rolum','Role'),result:t('Nəticə','Outcome')})){
   if(v(k)){const row=el('div');row.append(el('dt',label),el('dd',v(k)));dl.append(row)}
  }
  if(!old){$('#project-grid').prepend(c);document.body.append(d)}
 }
 function contact(config){
  const form=el('form','','sheet'),box=el('div','','fields')
  form.append(el('h2',t('Müraciət göndər','Send an inquiry')),box)
  const fields={name:t('Ad və soyad','Full name'),email:'E-mail',phone:t('Telefon (istəyə bağlı)','Phone (optional)'),company:t('Təşkilat (istəyə bağlı)','Company (optional)'),topic:t('Məqsəd','Purpose'),subject:t('Mövzu','Subject'),message:t('Mesaj','Message')}
  for(const [k,label] of Object.entries(fields)){
   const wrap=el('label',label,k==='message'?'wide':''),n=el(k==='topic'?'select':k==='message'?'textarea':'input')
   n.name=k;n.required=!['phone','company'].includes(k)
   if(k==='email')n.type='email'
   n.maxLength=({name:100,email:254,phone:40,company:150,subject:150,message:4000})[k]||80
   if(k==='topic'){
    n.add(new Option(t('Seçin','Select'),''))
    for(const s of t('İş təklifi|Layihə sifarişi|Veb-sayt|Əməkdaşlıq|Startap və investisiya|Təlim və mentorluq|Tədbirə dəvət|Müsahibə və media|Digər','Job offer|Project request|Website|Collaboration|Startup and investment|Training and mentoring|Event invitation|Media and interview|Other').split('|'))n.add(new Option(s,s))
   }
   wrap.append(n);box.append(wrap)
  }
  const check=el('div'),status=el('p'),send=el('button',t('Göndər','Send'),'btn primary')
  status.role='status';check.id='check';send.disabled=true
  form.append(el('p',t('Müraciətiniz saxlanılır və cavablandırılması üçün iki e-poçt ünvanına göndərilir.','Your request is stored and sent to two email addresses for follow-up.')),check,send,status)
  $('#request').append(form)
  const fail=()=>set(status,t('Forma hazırda əlçatan deyil. Yuxarıdakı e-poçt keçidindən istifadə edin.','Form unavailable. Please use the email link above.'))
  const js=el('script');js.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'
  let token,widget
  js.onload=()=>{widget=turnstile.render(check,{sitekey:config.site,action:'contact',size:'flexible',callback:x=>{token=x;send.disabled=false},'expired-callback':()=>send.disabled=true,'error-callback':fail})}
  js.onerror=fail;document.head.append(js)
  form.onsubmit=async ev=>{
   ev.preventDefault();send.disabled=true;set(status,'…')
   try{
    const r=await post({op:'contact',token,data:Object.fromEntries(new FormData(form))})
    if(!r.ok||!(await r.json()).saved)throw Error()
    form.reset();set(status,t('Müraciətiniz qeydə alındı. Təşəkkürlər!','Your request was saved. Thank you!'))
   }catch{fail()}finally{turnstile.reset(widget)}
  }
 }
 try{
  if(location.protocol==='file:')return
  const cfg=await (await fetch('/api',{signal:AbortSignal.timeout(6000)})).json()
  const list=merge(cfg.items)
  for(const row of [...cfg.items].reverse())change({...row,fields:JSON.parse(row.data)})
  each('[data-kind]',b=>set(b.querySelector('span'),all('.document').filter(n=>b.dataset.kind==='all'||n.dataset.type===b.dataset.kind).length))
  if(!$('.document[data-number="10"]'))$('[data-diploma]')?.remove()
  if(cfg.items.some(x=>['profile','experience','project','cert'].includes(x.kind)&&x.pub!==0))
   each('.cv',a=>a.onclick=ev=>{ev.preventDefault();printCV(list,en)})
  each('.cv',a=>a.addEventListener('click',()=>track('cv')))
  if(cfg.enabled)contact(cfg)
  track(en?'en':'az')
 }catch(err){console.warn('Static portfolio mode',err)}
 finally{
  if(!$('#posts').children.length){$('#blog').hidden=true;$('nav a[href="#blog"]').hidden=true}
  const js=el('script');js.src=src;document.head.append(js)
 }
})()
