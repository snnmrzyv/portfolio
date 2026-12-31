from content import content,linkedin,github
from additions import documents,PHONE,EMAIL
import json
from pathlib import Path
items={}
for en in [False,True]:
 d=content(en)
 def add(kind,key,**fields):
  v=items.setdefault(key,dict(id=key,kind=kind,pub=1,fields={}))['fields']
  for k,val in fields.items():
   v[k if k in ['image','link','email','phone','linkedin','github','category','type','group','angle','color','count','repo'] else k+('En' if en else '')]=str(val)
 add('profile','profile',name=d['name'],bio=d['bio'],story='\n'.join(d['story']),city=d['city'],degree=d['degree'],uni=d['uni'],email=EMAIL,phone=PHONE,linkedin=linkedin,github=github)
 add('settings','settings',color='#215ef5',count=6)
 for p in d['projects']:
  add('project',p['id'],**{k:p.get(k,'') for k in ['title','status','lead','problem','solution','tech','role','result','repo']},link=p.get('url',''),category=p['categories'],image='/assets/'+('logos/'+p['logo'] if p['logo'] else p['id']+'.svg'))
 for i,(g,o,r,t) in enumerate(d['roles']):add('experience','role-'+str(i),title=o,role=r,lead=t,group=g)
 for doc in documents(d['tr']):add('cert','cert-'+str(doc.no),type=doc.category,angle=doc.rotation,title=doc.title,lead=doc.detail,image=f'/assets/awards/{doc.no:02d}.'+('png' if doc.no==12 else 'jpeg'))
Path('dist/base.js').write_text('window.seed='+json.dumps(list(items.values()),ensure_ascii=False,indent=2),encoding='utf8')
cvdata=[]
for en in [False,True]:
 d=content(en)
 cvdata.append([[' · '.join([label,', '.join(terms)]) for _,label,terms in d['skills']],[' · '.join([name,role]) for _,name,role,text in d['awards'] if name!='FlowBakh']])
with Path('dist/base.js').open('a',encoding='utf8') as file:
 file.write(';\nwindow.cvdata='+json.dumps(cvdata,ensure_ascii=False))
