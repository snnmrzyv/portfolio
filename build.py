from content import content, linkedin, github
import json
import re
from pathlib import Path
from html import escape
from additions import EMAIL, PHONE, STARTUP_II, STARTUP_III, AZ2
import sections
out=Path('dist')
icons={
   'mail':'<rect x="2" y="4.5" width="20" height="15" rx="3"/><path d="m3 6 9 7 9-7"/>',
   'phone':'<path d="M6.7 3h-2A2 2 0 0 0 2.6 5.3C3.6 14 10 20.5 18.7 21.4A2 2 0 0 0 21 19v-2.4l-5-2.2-2.1 2A15.8 15.8 0 0 1 7.6 10l2-2.3L7.5 3Z"/>',
   'copy':'<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M15.5 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h1"/>',
   'link':'<path d="M10 13a5 5 0 0 0 7 .1l3-3a5 5 0 0 0-7-7l-2 2M14 11a5 5 0 0 0-7-.1l-3 3a5 5 0 0 0 7 7l2-2"/>',
   'search':'<circle cx="10" cy="10" r="6.8"/><path d="m15 15 6 6"/>',
   'moon':'<path d="M20.6 14.1A9 9 0 0 1 9.9 3.4a9 9 0 1 0 10.7 10.7Z"/>',
   'sun':'<circle cx="12" cy="12" r="4.1"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19m0-14-1.4 1.4M6.4 17.6 5 19"/>',
   'menu':'<path d="M3 8h18M3 16h18"/>',
   'close':'<path d="m6 6 12 12M18 6 6 18"/>',
   'plus':'<path d="M12 5v14M5 12h14"/>',
   'download':'<path d="M12 3v12M7 10l5 5 5-5M4 15v4c0 1 .5 1.5 1.5 1.5h13c1 0 1.5-.5 1.5-1.5v-4"/>',
   'grid':''.join(f'<rect x="{x}" y="{y}" width="6.7" height="6.7" rx="1.2"/>' for x in [3,14] for y in [3,14]),
   'pin':'<path d="M20 10c0 5.3-8 12-8 12s-8-6.7-8-12a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/>',
   'linkedin':'<path stroke="none" fill="currentColor" d="M20.45 2H3.55C2.7 2 2 2.69 2 3.55v16.9A1.55 1.55 0 0 0 3.55 22h16.9A1.55 1.55 0 0 0 22 20.45V3.55C22 2.69 21.3 2 20.45 2ZM8 19H5V9.5h3V19ZM6.5 8.2a1.74 1.74 0 1 1 0-3.48 1.74 1.74 0 0 1 0 3.48ZM19 19h-3v-4.62c0-1.1-.02-2.53-1.54-2.53-1.55 0-1.79 1.2-1.79 2.45V19H9.7V9.5h2.85v1.3h.04a3.12 3.12 0 0 1 2.84-1.56C18.46 9.24 19 11.2 19 13.75Z"/>',
   'github':'<path stroke="none" fill="currentColor" d="M12 .9C5.87.9.9 5.87.9 12A11.1 11.1 0 0 0 8.49 22.54c.55.1.75-.24.75-.53l-.01-2.06C6.14 20.62 5.5 18.64 5.5 18.64c-.51-1.27-1.24-1.61-1.24-1.61-1-.69.08-.68.08-.68 1.12.08 1.7 1.14 1.7 1.14.98 1.7 2.6 1.2 3.23.92.1-.72.39-1.21.7-1.49-2.46-.28-5.05-1.23-5.05-5.48 0-1.21.43-2.2 1.14-2.97-.11-.28-.49-1.41.11-2.94 0 0 .93-.3 3.06 1.13a10.5 10.5 0 0 1 5.56 0c2.12-1.43 3.05-1.13 3.05-1.13.6 1.53.23 2.66.12 2.94.71.77 1.14 1.76 1.14 2.97 0 4.26-2.6 5.19-5.07 5.47.4.35.76 1.03.76 2.08l-.01 3.02c0 .29.2.64.76.53A11.1 11.1 0 0 0 12 .9Z"/>',
   'edu':'<path d="M2 9l10-5 10 5-10 5zM6 11v5c4 3.5 8 3.5 12 0v-5m4-2v7"/>',
   'code':'<path d="m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16"/>',
   'layers':'<path d="m12 3 10 5-10 5L2 8l10-5ZM2 12l10 5 10-5M2 16l10 5 10-5"/>',
   'database':'<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 4 16 4 16 0V6M4 12c0 4 16 4 16 0"/>',
   'pen':'<path d="m3 3 14 4 1 8-3 3-8-1-4-14Zm0 0 7 7m3 10 7-7 2 2-7 7z"/><circle cx="11.5" cy="11.5" r="2"/>',
   'nodes':'<path d="m8 7 8 10m0-10L8 17M6 8v8m12-8v8"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="2.5"/>' for x in [6,18] for y in [5.5,18.5]),
   'pause':'<path stroke-width="2.8" d="M8.5 6v12m7-12v12"/>',
   'play':'<path fill="currentColor" d="M8 5v14l11-7z"/>'
}
def icon(k):
    return f'<svg class="icon {k}" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'
mark='<svg class="mark" viewBox="0 0 57 30" fill="currentColor" aria-hidden="true"><path d="M0 28l3.7-6h10.8l1.9-3.3H9.2c-4.4 0-6.1-3.1-4-6.7l3.6-6C10.4 3.2 12.6 2 16.2 2H30l-3.7 6.1H15.6l-2 3.3h7.7c4.1 0 5.8 3.1 3.7 6.6l-3.7 6.2c-1.5 2.5-3.6 3.8-7.2 3.8Z"/><path d="M21.2 28 36.5 2h6.4l-2.5 12L50.2 2H57l-6 26h-6.9l3.4-13-10.8 13h-4.2l2.9-13-7.6 13Z"/></svg>'
(out/'assets/favicon.svg').write_text(mark.replace('class="mark"','xmlns="http://www.w3.org/2000/svg"').replace('currentColor','#2462f5'))
def ext(href,body,cls=''):
    return f'<a class="{cls}" href="{escape(href)}" target="_blank" rel="noopener noreferrer">{body}</a>'
def build(en):
    data=content(en)
    tr=data['tr']
    name=data['name']
    nav=data['nav']
    lang=tr("az","en")
    flag=lang.upper()
    cv=f'<a class="btn cv" href="/assets/Sanan-Mirzayev-CV-{flag}.pdf" download>{icon("download")}{tr("CV-ni yüklə","Download CV")}</a>'
    title=tr('Sənan Mirzəyev — Full-stack proqramçı və məhsul qurucusu','Sanan Mirzayev — Full-Stack Developer & Product Builder')
    headline=tr(["Real problemləri","həll edən rəqəmsal","məhsullar yaradıram"],["Building digital","products that solve","real problems"])
    headline=' '.join(f'<span>{t}{"<em>.</em>" if i==2 else ""}</span>' for i,t in enumerate(headline))
    anchor=''.join(f'<a href="#{k}">{text}</a>' for k,text in (nav[:3]+[("blog",tr("Bloq","Blog"))]+nav[3:]))
    langs=''.join(f'<a href="{link}" lang="{lg}" hreflang="{lg}" '+('aria-current="page"' if lang==lg else '')+f'>{lg.upper()}</a>' for lg,link in [('az','/'),('en','/en/')])
    social=ext(linkedin,icon('linkedin')+'LinkedIn')+ext(github,icon('github')+'GitHub')
    person={'@context':'https://schema.org','@type':'Person','name':name,'alternateName':tr("Sanan Mirzayev","Sənan Mirzəyev"),'jobTitle':'Full-Stack Developer','sameAs':[linkedin,github],'description':data['bio'],'affiliation':{'@type':'CollegeOrUniversity','name':data['uni']}}
    person.update(email=EMAIL,telephone=PHONE)
    skills=''.join(f'<div class="skill"><dt>{icon(i)}{label}</dt><dd>'+' '.join(f'<span>{s}</span>' for s in items)+'</dd></div>' for i,label,items in data['skills'])
    cards=dialogs=''
    for p in data['projects']:
        k=p['id']
        artwork=sections.artwork(p)
        categories=p['categories']+(' github' if p.get('repo') else '')
        terms=escape(' '.join([p['title'],p.get('alias',''),p['lead'],p.get('tech',''),p['status'],categories]),quote=True)
        cards+=f'''<article class="project reveal" data-tags="{categories}" data-terms="{terms}">{artwork}
            <div class="project-info"><div><span class="status">{p["status"]}</span>
            <h3><button data-case="{k}" aria-haspopup="dialog">{p["title"]}</button></h3></div>
            <span class="plus-circle">{icon("plus")}</span></div>
            <p>{p["lead"]}</p></article>'''
        dialogs+=f'''<dialog id="{k}" aria-labelledby="title-{k}">
        <div class="dialog-scroll"><div class="dialog-nav"><span class="status">{p["status"]}</span>
        <div class="langs" aria-label="{tr("Dil","Language")}">{langs}</div><button aria-label="{tr('Bağla','Close')}" class="close-btn" autofocus>{icon("close")}</button></div>
        {sections.project_body(p,tr,icon,ext)}</div></dialog>'''
    dialogs+=sections.viewer(tr,icon)
    def collection(key,cats):
        html='<div class="switches" role="group" aria-label="'+dict(nav)[key]+'">'
        for n,cat in enumerate(cats):
            html+=f'<button aria-pressed="{str(n==0).lower()}" aria-controls="{key}-{n}">{cat}</button>'
        html+='</div>'
        for n,cat in enumerate(cats):
            if key=='awards' and n==2:
                html+=sections.library_section(tr,icon)
                continue
            html+=f'<ul id="{key}-{n}" class="entries"'+(' hidden' if n else '')+'>'
            for idx,org,role,desc in data['awards' if key=='awards' else 'roles']:
                if n==idx:
                    source=None
                    if key=='awards' and n==0:
                        if 'Youth.az' in role: source=STARTUP_III
                        if 'TibbX' in role: source=STARTUP_II
                        if org=='AI in Healthcare 2026': source=AZ2
                    reference=ext(source,tr('AzTU-da bax','View on AzTU'),'source-link') if source else ''
                    html+=f'<li><h3>{org}</h3><div><strong>{role}</strong>'+ (f'<p>{desc}</p>' if desc else '')+reference+'</div></li>'
            html+='</ul>'
        return html
    experience=collection('experience',tr(['Liderlik','Təlimçilik və könüllülük'],['Leadership','Teaching and volunteering']))
    awards=collection('awards',tr(['Yarışlar','Qrantlar və təqaüdlər','Sertifikatlar'],['Competitions','Grants and scholarships','Certificates']))
    heading=lambda t:f'<h2 class="section-title">{t}</h2>'
    toggle=tr('Tünd rejim','Dark mode')
    playlabel=tr('Hərəkəti başlat','Play animation')
    pauselabel=tr('Hərəkəti dayandır','Pause animation')
    page=f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{name} · {data['bio']}">
<meta name="author" content="{name}">
<meta name="theme-color" content="#f8fafc">
<meta property="og:title" content="{title}">
<meta property="og:type" content="profile">
<meta property="og:description" content="{data['bio']}">
<meta property="og:locale" content="{tr('az_AZ','en_US')}">
<link rel="alternate" hreflang="az" href="/">
<link rel="alternate" hreflang="en" href="/en/">
<link rel="alternate" hreflang="x-default" href="/">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="preload" href="/assets/inter-latin-wght-normal.woff2" as="font" crossorigin>
<link rel="preload" href="/assets/inter-latin-ext-wght-normal.woff2" as="font" crossorigin>
<script>try{{if(localStorage.getItem('theme')==='dark')document.documentElement.dataset.theme='dark'}}catch{{}}</script>
<script type="application/ld+json">{json.dumps(person,ensure_ascii=False)}</script>
<link rel="stylesheet" href="/fonts.css">
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/portfolio.css">
<script src="/app.js" defer></script>
<link rel="stylesheet" href="/extras.css">
<script src="/base.js" defer></script>
<script src="/shared.js" defer></script>
<script src="/extras.js" defer></script>
</head>
<body id="top">
<a href="#main" class="skip">{tr('Məzmuna keç','Skip to content')}</a>
<header>
<div class="wrap topbar">
<a class="brand" href="#top">{mark}<span>{name}</span></a>
<nav id="nav" aria-label="{tr('Əsas menyu','Main menu')}">{anchor}</nav>
<div class="tools">
<div class="langs" aria-label="{tr('Dil','Language')}">{langs}</div>
<button class="theme" aria-label="{toggle}" data-dark="{toggle}" data-light="{tr('Açıq rejim','Light mode')}">{icon('moon')}{icon('sun')}</button>
<button class="hamburger" aria-label="{tr('Menyu','Menu')}" aria-expanded="false" aria-controls="nav">{icon('menu')}{icon('close')}</button>
</div></div>
</header>
<main id="main">
<section class="hero wrap" aria-labelledby="headline">
 <div class="intro">
 <div class="eyebrow">{tr('Full-stack proqramçı','Full-Stack Developer')} <span>·</span> {tr('Məhsul qurucusu','Product Builder')}</div>
 <h1 id="headline">{headline}</h1>
 <p>{data["bio"]}</p>
 <div class="actions"><a href="#projects" class="primary btn">{icon('grid')}{tr('Layihələrə bax','View projects')}</a>{cv}</div>
 <div class="socials">{social}<span class="location">{icon('pin')}{data["city"]}</span></div>
 </div>
 <div class="sculpture">
    <div class="draft" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
    <canvas aria-hidden="true" width="600" height="600"></canvas>
    <button class="motion" data-play="{playlabel}" data-pause="{pauselabel}" aria-label="{pauselabel}">{icon('pause')}{icon('play')}</button>
 </div>
</section>
<div class="wrap">
<section class="chapter split reveal" id="about">
<div class="about-media">{heading(nav[0][1])}
<figure><img src="/assets/photos/supautism.jpg" alt="{data['name']} · SupAutism" width="1280" height="960" loading="lazy">
<figcaption>{tr('SupAutism-in təqdimatı · AzTU','Presenting SupAutism · AzTU')}</figcaption></figure></div>
<div class="story"><p class="summary">{data['story'][0]}</p><p>{data['story'][1]}</p><p>{data['story'][2]}</p>
<div class="edu">{icon("edu")}<div><strong>{data['uni']} (AzTU)</strong><p>{data['degree']}</p></div><span>2023–2027</span></div></div>
</section>
<section class="chapter split reveal" id="skills">
{heading(tr("Texniki bacarıqlar","Technical skills"))}<dl>{skills}</dl>
</section>
<section class="chapter" id="projects">
{heading(tr('Seçilmiş layihələr','Selected projects'))}
{sections.controls(tr,icon)}
<div class="gallery" id="project-grid">{cards}</div>
{sections.footer_controls(tr,icon)}
</section>
<section class="chapter" id="blog"><h2 class="section-title">{tr("Bloq","Blog")}</h2><div id="posts"></div></section>
<section class="chapter split reveal" id="experience">
{heading(tr('Təcrübə və liderlik','Experience and leadership'))}<div>{experience}</div>
</section>
<section class="chapter split reveal" id="awards">
{heading(tr('Mükafatlar və hakatonlar','Awards and hackathons'))}<div>{awards}</div>
</section>
</div>
<section id="contact">
<div class="wrap">
<div class="contact-group"><div>
<div class="eyebrow">{nav[-1][1]}</div>
<h2>{tr('Gəlin danışaq','Let’s talk')}<em>.</em></h2>
<p>{tr('Yeni məhsul ideyanı və ya əməkdaşlıq təklifini müzakirə etmək üçün mənə yaz.','Get in touch to discuss a product idea or a collaboration.')}</p></div>
{sections.contacts(tr,icon,ext,cv,linkedin,github)}</div>
<div id="request"></div><footer><a class="brand" href="#top">{mark}{name}</a><span>{data["city"]}</span><a href="#top">{tr('Əvvələ qayıt','Back to top')}</a></footer>
</div></section>
</main>
{dialogs}
</body></html>'''
    # Explicit filenames let both language editions open via file:// or any static server.
    prefix='../' if en else './'
    page=(page.replace('href="/en/"','href="'+prefix+'en/index.html"')
              .replace('href="/"','href="'+prefix+'index.html"')
              .replace('href="/','href="'+prefix)
              .replace('src="/','src="'+prefix))
    # Keep each layout block on its own line in the editable HTML files.
    blocks = r'(?:article|section|header|footer|nav|main|dl|dialog|li|ul|div|figure|body|head)'
    page = re.sub(r'(?=</?' + blocks + r'\b)', '\n', page)
    page = re.sub(r'(</?' + blocks + r'\b[^>]*>)', r'\1\n', page)
    page = page.replace('><button', '>\n<button').replace('</a><a', '</a>\n<a')
    level = 0
    lines = []
    for line in (row.strip() for row in page.splitlines()):
        if not line:
            continue
        if re.match(r'</' + blocks + r'\b', line):
            level -= 1
        lines.append('  ' * level + line)
        if re.match(r'<' + blocks + r'\b', line):
            level += 1
    assert level == 0
    page = '\n'.join(lines) + '\n'
    (out/('en/index.html' if en else 'index.html')).write_text(page,encoding='utf-8')
if __name__=='__main__':
    import seed
    build(False)
    build(True)
