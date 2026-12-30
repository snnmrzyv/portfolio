"""Generate the two downloadable, searchable one-page résumés."""
from content import content,linkedin,github,play
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from os import environ
from additions import EMAIL, PHONE, PHONE_DISPLAY
for ident,f in [('I','400Regular'),('B','700Bold')]:
    pm.registerFont(TTFont(ident,str(Path(environ.get('INTER_FONT_DIR','source-fonts'))/f'Inter_{f}.ttf')))
W,H=A4
ink='#0B0D10'
slate='#3B475A'
blue='#1C56DA'
line='#D1D9E5'
def resume(en):
    d=content(en)
    t=d['tr']
    lang=t('AZ','EN')
    c=Canvas(f'dist/assets/Sanan-Mirzayev-CV-{lang}.pdf',pagesize=A4,lang=t('az','en'),pageCompression=1)
    c.setTitle(d['name']+' — CV ('+lang+')')
    c.setAuthor(d['name'])
    def label(x,y,v,fs=10,fc=ink,f='I',link=None):
        c.setFillColor(HexColor(fc));c.setFont(f,fs);c.drawString(x,H-y,v)
        w=pm.stringWidth(v,f,fs)
        assert x+w<=W-27,(x,v,w)
        if link:c.linkURL(link,(x,H-y-3,x+w,H-y+fs+1),relative=0,thickness=0)
    def rule(x,y,w,col=line,th=.6):
        c.setStrokeColor(HexColor(col));c.setLineWidth(th);c.line(x,H-y,x+w,H-y)
    def para(x,y,w,v,fs=10,lh=14.5,fc=slate,f='I'):
        for s in simpleSplit(v,f,fs,w):
            label(x,y,s,fs,fc,f);y+=lh
        return y
    def heading(x,y,txt):
        rule(x,y-3.5,15,blue,1.75)
        label(x+22,y,txt,11,blue,'B')
        return y+22
    def entry(x,y,w,title,text,fs=10,lh=14,extra=8):
        y=para(x,y,w,title,fs+.4,lh+.5,ink,'B')+1
        return para(x,y,w,text,fs,lh)+extra
    label(34,59,d['name'],28,ink,'B')
    label(35,81,t('Full-stack proqramçı · Məhsul qurucusu','Full-Stack Developer · Product Builder'),12,slate)
    label(369,27,d['city']+'   ·   '+PHONE_DISPLAY,9.3,slate)
    label(369,43,EMAIL,9.5,blue,'I','mailto:'+EMAIL)
    c.linkURL('tel:'+PHONE,(369,H-30,W-27,H-17),relative=0,thickness=0)
    label(369,58,'linkedin.com/in/senan-mirzeyev',9.4,blue,'I',linkedin)
    label(369,75,'github.com/snnmrzyv',9.4,blue,'I',github)
    rule(35,98,W-70,ink,.9)
    y=para(35,121,W-70,t('Veb-platformalar və süni intellekt əsaslı məhsullar hazırlayıram. İdeyanın formalaşmasından interfeysin dizaynına və ilk işlək versiyanın hazırlanmasına qədər prosesi idarə edirəm.','I build web platforms and AI-powered products. I lead the process from defining a user need and designing the interface to delivering the first working version.'),11,16,ink)
    x1,x2,w1,w2=35,242,179,319
    y=y+14
    left=heading(x1,y,t('Təhsil','Education'))
    left=entry(x1,left,w1,d['uni']+' (AzTU)',d['degree']+' · 2023–2027',9.7,13.35)
    left=heading(x1,left+14,t('Texniki bacarıqlar','Technical skills'))
    for i,(_,title,items) in enumerate(d['skills']):
        if i==4:items=t(['Prompt mühəndisliyi','NotebookLM ilə RAG','maşın öyrənməsi','süni intellektlə veb və məhsul hazırlığı','proqram arxitekturası'],['Prompt engineering','RAG with NotebookLM','machine learning','AI-powered web development','software architecture'])
        left=entry(x1,left,w1,title,', '.join(items),9.45,13.25,7.2)
    left=heading(x1,left+12,t('Seçilmiş nailiyyətlər','Selected achievements'))
    for title,body in [
        ('AI in Healthcare 2026',t('Azərbaycan və Qafqaz üzrə 1-ci, dünya üzrə 21-ci yer.','1st in Azerbaijan and the Caucasus, 21st worldwide.')),
        (t('AzTU Startap Günləri','AzTU Startup Days'),t('TibbX ilə 1-ci yer (2025), Youth.az ilə 2-ci yer (2026).','1st with TibbX (2025), 2nd with Youth.az (2026).')),
        ('Engage 2 Hackathon',t('Az2 komandası ilə Zaqrebdə iştirak, oktyabr 2026.','Team Az2, Zagreb, Croatia, October 2026.')),
        ('MIT Academy',t('Front-end proqramlaşdırma üzrə təqaüd.','Front-end development scholarship.'))]:
        left=entry(x1,left,w1,title,body,9.45,13.15,6)
    right=heading(x2,y,t('Layihələr','Projects'))
    projects=[
      ('SupAutism · '+t('Təsisçi və layihə rəhbəri','Founder and product lead'),t('Autizm spektrində olan uşaqların valideynləri üçün ATEC əsasında inkişaf izləmə, gündəlik plan və süni intellekt əsaslı çatbot. Gənclər Fondundan 4 200 AZN qrant qazandıq və tətbiqi Google Play-də yayımladıq.','Led development of a platform for families of children on the autism spectrum, combining ATEC progress tracking, daily plans and an AI chatbot. Secured a 4,200 AZN Youth Foundation grant and published the app on Google Play.')),
      ('BookLoop · '+t('Həmtəsisçi və front-end proqramçı','Co-founder and front-end developer'),t('Kitab mübadiləsi və BookPoints sistemi üçün interfeys hazırlayır və onu backend ilə inteqrasiya edirəm. Laravel, Livewire, Alpine.js və Tailwind CSS ilə işləyirəm. Layihəni 12-ci Bakı Beynəlxalq Kitab Sərgisində təqdim etdik.','Designing the interface and integrating it with the backend for a student book exchange based on BookPoints. Working with Laravel, Livewire, Alpine.js and Tailwind CSS. Our team presented BookLoop at the 12th Baku International Book Fair.')),
      (t('Youth.az · Komanda rəhbəri və dizayner','Youth.az · Team lead and designer'),t('Təqaüd, təcrübə və könüllülük imkanlarını gənclər üçün bir platformada topladıq. AzTU Startap Günləri III-də 2-ci yeri bölüşdük.','Led a platform bringing together scholarships, internships and volunteering opportunities. Tied for second place at AzTU Startup Days III.')),
      (t('TibbX · Dizayner','TibbX · Designer'),t('Onlayn həkim qəbulu və elektron reseptlər üçün veb-prototip. AzTU Startap Günləri II-də 1-ci yer qazandıq.','Designed a web prototype for online appointments and e-prescriptions. Our team won AzTU Startup Days II.')),
      ('Strong Brain Academy',t('Akademiyanın veb-saytını hazırlayıram.','Developing the academy’s website.')),
      (t('AzTU TEC və İdeOn · Rəqəmsal biletləmə','AzTU TEC and IdeOn · Digital ticketing'),t('Tədbirlər üçün qeydiyyat, layihə qəbulu və elektron bilet sistemlərinin hazırlanmasında iştirak etdim.','Helped build event registration, project submission and ticketing workflows.'))]
    for title,body in projects:right=entry(x2,right,w2,title,body,10,14,9)
    right=heading(x2,right+11,t('Liderlik, təlimçilik və könüllülük','Leadership, teaching and volunteering'))
    leadership=[
      (t('AzTU TGT · Sədr','AzTU Student Youth Organization · Chair'),t('İnnovasiya və Rəqəmsal İnkişaf Departamenti, dekabr 2025 – hazırda.','Innovation and Digital Development Department, December 2025 – present.')),
      (t('UI/UX və Figma · Təlimçi','UI/UX and Figma · Instructor'),t('Tələbələrə interfeys dizaynı və prototipləmə dərsləri keçirəm.','I teach interface design and prototyping to students.')),
      ('AzTU TEC · '+t('İdeOn','IdeOn'),t('TEC İdarə Heyətinin və Rəqəmsallaşma komandasının üzvü, İdeOn düşərgəsinin layihə rəhbəri və koordinatoru.','Board member and digitalization team member at the Student Scientific Society. Project lead and coordinator of the IdeOn youth camp.')),
      ('SOCAR · ICF Azerbaijan Chapter',t('SOCAR-da tədbir logistikası və koordinasiyası, ICF-də isə sosial media üzrə könüllü kimi çalışmışam.','Volunteered in event logistics and coordination at SOCAR and in social media management at ICF Azerbaijan.'))]
    for title,body in leadership:right=entry(x2,right,w2,title,body,10,14,9)
    print(lang,left,right)
    rule(35,810,W-70)
    c.showPage();c.save()
for en in (False,True):resume(en)
