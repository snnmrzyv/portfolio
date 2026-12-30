"""HTML components shared by the two language editions."""
from html import escape
from additions import documents, EMAIL, PHONE, PHONE_DISPLAY
from content import radio

def artwork(project):
    k = project['id']
    if project['logo']:
        return f'''<span class="cover branded {k}">
          <img src="/assets/logos/{project['logo']}" loading="lazy" decoding="async" alt="">
        </span>'''
    return f'<span class="cover {k}"><img src="/assets/{k}.svg" width="800" height="400" loading="lazy" decoding="async" alt=""></span>'

def controls(t,icon):
    options = [('all',t('Hamısı','All')),('web',t('Veb-platformalar','Platforms')),
               ('ai',t('Süni intellekt','AI')),('tools',t('Alətlər','Tools')),('github','GitHub')]
    filters = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in options)
    hint = t('Layihə və ya texnologiya','Project or technology')
    return f'''<div class="project-tools">
        <div class="filters" role="group" aria-label="{t('Layihə növləri','Filter projects')}">{filters}</div>
        <label class="project-search">{icon("search")}<input type="search" id="find-project" aria-label="{hint}" placeholder="{hint}" autocomplete="off"></label>
    </div>'''

def footer_controls(t,icon):
    return f'''<div class="project-footer">
        <span class="visually-hidden" id="found" aria-live="polite"></span>
        <button class="btn expand" hidden>{icon('plus')}<span></span></button>
        <div class="empty-state" hidden>
          <p>{t('Axtarışa uyğun layihə tapılmadı.','No projects match your search.')}</p>
          <button id="reset-search">{t('Axtarışı təmizlə','Reset search')}</button>
        </div>
    </div>'''

def project_body(p,t,icon,ext):
    key=p['id']
    sections={'problem':t('Problem','Problem'),'solution':t('Həll','Solution'),
              'tech':t('Texnologiyalar','Technology'),'role':t('Rolum','My role'),'result':t('Nəticə','Outcome')}
    if key=='receipt':
        sections.update(tech=t('Planlaşdırılan texnologiyalar','Planned technologies'),
                        result=t('Hazırkı mərhələ','Current stage'),solution=t('Təklif olunan həll','Proposed solution'))
    if key=='academy':
        sections.update(result=t('Hazırkı mərhələ','Current stage'))
    if key=='youth':
        sections['tech']=t('Platforma','Platform')
    cases=''.join(f'<div><dt>{label}</dt><dd>{p[k]}</dd></div>' for k,label in sections.items() if k in p)
    alias=f'<p>{p["alias"]}</p>' if p.get("alias") else ''
    quote=f'<blockquote>“{p["quote"]}”</blockquote>' if p.get('quote') else ''
    photo=''
    if p.get('photo'):
        photo=f'''<figure class="photo">
          <img loading="lazy" src="/assets/photos/{key}.jpg" alt="{p['photo']}">
          <figcaption>{p['photo']}</figcaption></figure>'''
    actions=[]
    if p.get('url'):
        actions.append(ext(p['url'],p['link'],'btn primary'))
    if p.get('repo'):
        actions.append(ext(p['repo'],icon('github')+'GitHub','btn'))
    if p.get('source'):
        actions.append(ext(p['source'],t('Müsabiqə nəticələri','Competition results'),'btn'))
    if p.get('more'):
        actions.append(ext(p['more'],t('AzTU-da oxu','Read on AzTU'),'btn'))
    if key=='bookloop':
        actions.append(ext(radio,'AvtoFM','btn'))
    if key=='youth':
        actions.append('<button class="btn" data-diploma>'+t('Diploma bax','View diploma')+'</button>')
    actions.append(f'<button class="btn" data-copy="link">{icon("link")}{t("Keçidi kopyala","Copy link")}</button>')
    return f'''<div class="case-body">
        <h2 id="title-{key}">{p['title']}</h2>{alias}{quote}
        <div class="case-actions">{''.join(actions)}</div>
        {photo}<dl>{cases}</dl>
        <p class="copy-state" role="status"></p>
    </div>'''

def library_section(t,icon):
    types={'certificate': t('Sertifikat','Certificate'), 'diploma':t('Diplom','Diploma'), 'thanks':t('Təşəkkürnamə','Appreciation')}
    categories=[('all',t('Hamısı','All')),('certificate',t('Sertifikatlar','Certificates')),
                ('thanks',t('Təşəkkürnamələr','Appreciation')), ('diploma', t('Diplom','Diploma'))]
    items=documents(t)
    filters=''.join(f'<button data-kind="{key}" aria-pressed="{str(key=="all").lower()}">{label} <span>{sum(key=="all" or key==d.category for d in items)}</span></button>' for key,label in categories)
    tiles=[]
    for doc in items:
        path=f'/assets/awards/{doc.no:02d}.'+('png' if doc.no==12 else 'jpeg')
        tiles.append(f'''<button class="document" data-number="{doc.no}" data-type="{doc.category}" data-turn="{doc.rotation}" aria-haspopup="dialog">
            <span class="paper-view"><img src="{path}" class="turn{doc.rotation}" loading="lazy" alt=""></span>
            <span class="doc-kind">{types[doc.category]}</span>
            <strong>{doc.title}</strong>
            <span class="doc-desc">{doc.detail}</span>
        </button>''')
    return f'''<div id="awards-2" class="entries certificate-panel" hidden>
       <div class="filters doc-tools" role="group" aria-label="{t('Sənədin növü','Document type')}">{filters}</div>
       <div class="doc-grid">{''.join(tiles)}</div>
    </div>'''

def viewer(t,icon):
    return f'''<dialog id="document-view" aria-labelledby="document-title">
        <div class="dialog-nav"><span id="document-type" class="status"></span>
        <button class="close-btn" autofocus aria-label="{t('Bağla','Close')}">{icon("close")}</button></div>
        <div class="doc-body">
          <div class="paper-view big"><img id="document-image" alt=""></div>
          <div class="doc-caption"><h2 id="document-title"></h2><p id="document-desc"></p></div>
          <div class="doc-controls">
            <button data-step="-1">{t('Əvvəlki','Previous')}</button>
            <span id="document-pos" aria-live="polite"></span>
            <button data-step="1">{t('Növbəti','Next')}</button>
            <a id="document-open" target="_blank" rel="noopener">{t('Orijinalı aç','Open original')}</a>
          </div>
        </div>
    </dialog>'''

def contacts(t,icon,ext,cv,linkedin,github):
    return f'''<div class="contact-options">
        <div class="direct"><a href="mailto:{EMAIL}">{icon('mail')}{EMAIL}</a>
        <button data-copy="email" aria-label="{t('E-poçtu kopyala','Copy email address')}">{icon('copy')}</button></div>
        <div class="direct"><a href="tel:{PHONE}">{icon('phone')}{PHONE_DISPLAY}</a>
        <button data-copy="phone" aria-label="{t('Nömrəni kopyala','Copy phone number')}">{icon('copy')}</button></div>
        <p class="copy-state" role="status"></p>
        <div class="links">{ext(linkedin,icon('linkedin')+'LinkedIn','btn primary')}{ext(github,icon('github')+'GitHub','btn')}{cv}</div>
    </div>'''
