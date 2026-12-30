"""Portfolio entries added from project repositories and the AzTU registry."""
from collections import namedtuple

EMAIL = 'sennan.mirzeyev@gmail.com'
PHONE = '+994706055155'
PHONE_DISPLAY = '+994 70 605 51 55'
YOUTH = 'https://incubator.az/startuplar/youth-az/'
STARTUP_II = 'https://incubator.az/startap-gunleri/startap-gunl%C9%99ri-ii/'
STARTUP_III = 'https://incubator.az/startap-gunleri/startap-gunl%C9%99ri-iii/'
AZ2 = 'https://incubator.az/startuplar/az2/'
REPOS = {
    'tibbx': ('TibbX', 'tibb-x'),
    'karabakh': ('KarabakhX-Project', 'karabakh-x-project'),
    'solar': ('SolarGuard-A-', 'aztech-solar-guard-ai'),
    'schedule': ('UniC-dv-l', 'uni-c-dv-l'),
    'tempo': ('TempoTask', 'tempo-task-beta'),
    'timer': ('Hackathon-Timer', 'hackathon-timer-lime'),
}
CATEGORIES = {
    'supautism': 'web ai', 'bookloop':'web', 'youth':'web', 'tibbx':'web',
    'academy':'web', 'solar':'ai', 'karabakh':'web','tickets':'tools',
    'schedule':'tools','caspian':'ai','timer':'tools','tempo':'tools',
    'receipt':'web'
}
LOGOS = {
    k: k + ('.webp' if k in ('supautism','bookloop','academy') else '.png')
    for k in ('supautism','bookloop','academy','solar','tibbx','karabakh','tempo','youth')
}

def portfolio(original, t):
    projects = {p['id']:p for p in original}
    projects['bookloop'].update(
        url='https://aztu.edu.az/az/news/baki-beynelxalq-kitab-sergisinde-aztu-nun-bookloop-platformasi-teqdim-olunub-363601',
        link=t('AzTU-da oxu','Read on AzTU'),
        photo=t('12-ci Bakı Beynəlxalq Kitab Sərgisində BookLoop-un təqdimatı.','Presenting BookLoop at the 12th Baku International Book Fair.'))
    projects['supautism'].update(
        more='https://aztu.edu.az/az/news/aztu-telebesinin-muellifi-oldugu-supautism-layihesinin-teqdimati-kecirilib-9393',
        photo=t('AzTU-da SupAutism layihəsini təqdim edərkən.','Presenting SupAutism at AzTU.'))
    projects['youth'] = dict(
        title='Youth.az', status=t('MVP · 2-ci yer', 'MVP · 2nd place'),
        lead=t('Gənclər üçün təqaüdləri, təcrübə proqramlarını və könüllülük imkanlarını birləşdirən platforma.',
               'A single place for young people to find scholarships, internships and volunteer opportunities.'),
        problem=t('Elanlar ayrı-ayrı saytlarda və sosial şəbəkələrdə paylaşılır. Tələbələr uyğun proqramdan bəzən müraciət vaxtı bitəndən sonra xəbər tuturlar.',
                  'Students have to check several websites and social channels. Sometimes they discover the right program after the deadline.'),
        solution=t('Komandamız düşərgələri, yerli və beynəlxalq proqramları, pulsuz tədbirləri və tələbə endirimlərini kateqoriyalara ayıran sayt hazırladı.',
                   'We built a site that groups camps, local and international programs, free events and student discounts by category.'),
        role=t('Komanda rəhbəri və dizayner.','Team lead and designer.'),
        tech=t('Veb-platforma, kateqoriyalar üzrə axtarış və seçim.','Web platform with category-based browsing.'),
        result=t('23–24 yanvar 2026-cı ildə keçirilən AzTU Startap Günləri III müsabiqəsində komandamız 2-ci yeri bölüşdü. Layihə AzTU-nun startap reyestrində MVP kimi qeydiyyatdadır.',
                 'Our team tied for second place at AzTU Startup Days III on January 23–24, 2026. The project is listed as an MVP in AzTU’s startup registry.'),
        url=YOUTH,link=t('Startap reyestri','Startup registry'),source=STARTUP_III)
    projects['tibbx'] = dict(
        title='TibbX', status=t('Prototip · 1-ci yer','Prototype · 1st place'),
        lead=t('Onlayn həkim qəbulu, elektron resept və aptek xidmətləri üçün veb-prototip.',
               'A web prototype connecting online consultations, prescriptions and pharmacy services.'),
        problem=t('Həkimə yazılmaq, resept almaq və onu aptekə çatdırmaq üçün pasiyent bir neçə ayrı addım atır.',
                  'Patients have to coordinate appointments, prescriptions and pharmacy orders across separate services.'),
        solution=t('Prototipdə pasiyent, həkim və aptek üçün ayrı panellər hazırladıq. Pasiyent görüş sifarişindən dərman çatdırılmasına qədər prosesi bir interfeysdə izləyə bilir.',
                   'We designed separate dashboards for patients, doctors and pharmacies. The prototype brings appointments, electronic prescriptions and delivery into a single flow.'),
        tech='HTML, CSS, JavaScript',role=t('Komandada dizayner.','Designer on the project team.'),
        result=t('Komandamız 2025-ci ilin dekabrında AzTU Startap Günləri II müsabiqəsində 1-ci yeri qazandı. Layihə nəticələrdə “Tibb-X” adı ilə qeyd olunub.',
                 'Our team won first place at AzTU Startup Days II in December 2025. The organizers listed the project as Tibb-X.'),source=STARTUP_II)
    projects['academy'] = dict(
        title='Strong Brain Academy',status=t('Hazırlanır','In development'),
        lead=t('Strong Brain Academy üçün hazırladığım veb-sayt.','A website I’m developing for Strong Brain Academy.'),
        problem=t('Akademiyanın fəaliyyəti ilə tanış olmaq istəyənlər üçün vahid onlayn ünvan lazımdır.',
                  'People interested in the academy need a central place to learn about its work.'),
        solution=t('Akademiya üçün təqdimat saytı hazırlayıram.','I am building a website to introduce the academy and its work.'),
        role=t('Veb-proqramçı.','Web developer.'),
        result=t('Sayt üzərində iş davam edir.','Development is in progress.'))
    projects['solar'] = dict(
        title='SolarGuard AI',status=t('İnteraktiv simulyasiya','Interactive simulation'),
        lead=t('Günəş panellərinin vəziyyətini regionlar üzrə göstərən monitorinq paneli.',
               'A regional dashboard for monitoring solar panel conditions.'),
        problem=t('Çoxlu panel arasında təmizliyə və ya yoxlamaya ehtiyacı olanları tapmaq vaxt aparır.',
                  'It takes time to identify which panels across several sites need inspection or cleaning.'),
        solution=t('Region filtrlərini, panel statuslarını və ümumi göstəriciləri bir ekranda topladım.',
                   'I grouped regional filters, panel conditions and analytics in one dashboard.'),
        tech='HTML, CSS, JavaScript',role=t('İdarəetmə panelinin və simulyasiyanın veb-proqramlaşdırılması.','Web development for the dashboard and simulation.'),
        result=t('Demoda təmiz, tozlu və kritik vəziyyətdəki panelləri ayırmaq və dron göndərilməsini simulyasiya etmək olur.',
                 'The demo distinguishes clean, dusty and critical panels and simulates dispatching a drone.'))
    projects['karabakh'] = dict(
        title='KarabakhX',status='MVP',
        lead=t('Qarabağda tarixi məkanları, otelləri, restoranları və turları kəşf etmək üçün bələdçi.',
               'A guide to historic sites, hotels, restaurants and tours in Karabakh.'),
        problem=t('Səfər planlaşdıranlar görməli yerlər və yerli xidmətlər barədə məlumatı ayrı-ayrı mənbələrdən toplayırlar.',
                  'Trip planning often involves piecing together information about landmarks and local services from multiple sources.'),
        solution=t('Məkanları, turları və xidmətləri kateqoriyalara görə bir veb-bələdçidə topladım.',
                   'I organized landmarks, tours and services into a single browsable guide.'),
        tech='HTML, CSS, JavaScript',role=t('Veb-interfeysin hazırlanması.','Web interface development.'),
        result=t('MVP-də ziyarətçi fərqli kateqoriyaları gəzə və məkanlar haqqında məlumat ala bilir.',
                 'Visitors can browse categories and explore places in the working MVP.'))
    projects['schedule'] = dict(
        title='UniCədvəl',status=t('İşlək demo','Working demo'),
        lead=t('Universitet dərs cədvəllərinin tərtibini avtomatlaşdıran veb-tətbiq.',
               'A web app for generating university timetables.'),
        problem=t('Müəllimi, tələbə qrupunu, otağı və avadanlıq tələblərini eyni vaxtda nəzərə almaq çətindir.',
                  'Planners need to account for teachers, groups, rooms and equipment requirements at the same time.'),
        solution=t('Fənlər, qruplar, müəllimlər və auditoriyalar üçün idarəetmə bölmələrini cədvəl generatoru ilə birləşdirdim.',
                   'I connected subject, group, teacher and classroom management to a timetable generator.'),
        tech='HTML, CSS, JavaScript',role=t('Veb-tətbiqin hazırlanması.','Web application development.'),
        result=t('Demoda cədvəli yaratmaq, həftəlik görünüşdə yoxlamaq və Excel faylına çıxarmaq mümkündür.',
                 'The demo lets users generate a timetable, review it in a weekly grid and export it to Excel.'))
    projects['timer'] = dict(
        title='Hackathon Timer',status=t('İşlək demo','Working demo'),
        lead=t('Hakaton təqdimatları üçün böyük ekranda görünən geri sayım aləti.',
               'A stage countdown for hackathon presentations.'),
        problem=t('Komanda və aparıcı təqdimatın bitməsinə nə qədər vaxt qaldığını eyni anda görməlidirlər.',
                  'Presenters and the host need the same view of the remaining time.'),
        solution=t('İri rəqəmləri olan sadə səhnə taymeri hazırladım.','I built a minimal stage timer with large, legible digits.'),
        tech='HTML, CSS, JavaScript',role=t('İnterfeys və taymer məntiqinin hazırlanması.','Interface and countdown logic.'),
        result=t('Aparıcı beş dəqiqəlik geri sayımı başlada, dayandıra və növbəti komanda üçün sıfırlaya bilir.',
                 'The host can start, pause and reset a five-minute countdown between teams.'))
    projects['tempo'] = dict(
        title='TempoTask',status=t('İşlək demo','Working demo'),
        lead=t('Fokuslanmaq üçün şəxsi musiqi faylını seçməyə imkan verən Pomodoro taymeri.',
               'A Pomodoro timer that lets you choose your own audio for focus sessions.'),
        problem=t('Vaxtı izləmək və fon musiqisini idarə etmək üçün ayrı tətbiqlərə keçmək diqqəti yayındırır.',
                  'Switching between a timer and a separate music player can disrupt focus.'),
        solution=t('Pomodoro taymerini və şəxsi musiqi faylı seçimini eyni ekranda birləşdirdim.',
                   'I put a Pomodoro timer and a local audio file picker on the same screen.'),
        tech='HTML, CSS, JavaScript',role=t('İnterfeys və taymer funksiyalarının hazırlanması.','Interface and timer development.'),
        result=t('İstifadəçi 25 dəqiqəlik sessiyanı başlada, dayandıra, sıfırlaya və cihazından musiqi seçə bilir.',
                 'Users can start, pause or reset a 25-minute session and choose an audio file from their device.'))
    for key, (repo, demo) in REPOS.items():
        projects[key].update(repo='https://github.com/snnmrzyv/'+repo, url='https://'+demo+'.vercel.app/', link=t('Demoya bax','Open demo'))
    return [dict(projects[key],id=key,categories=categories,logo=LOGOS.get(key)) for key,categories in CATEGORIES.items()]

# Original photographs are kept intact. The viewer rotates landscape documents.
Document = namedtuple('Document', 'no category rotation title detail')

def documents(t):
    return [
        Document(10,'diploma',-90, 'Youth.az · '+t('Startap Günləri III','Startup Days III'),
                 t('2-ci yer · 23–24 yanvar 2026','2nd place · January 23–24, 2026')),
        Document(5,'certificate',0,'CAU Tech Hack 2026',
                 t('Səhiyyədə süni intellekt üzrə beynəlxalq hakaton · Daşkənd','International AI Healthcare Hackathon · Tashkent')),
        Document(13,'thanks',-90,'BookLoop',t('Layihənin hazırlanmasında fəal iştirak','Contribution to the development of BookLoop')),
        Document(14,'certificate',-90,t('İdeyadan Alqoritmə','From Idea to Algorithm'),
                 t('Şəki · Süni intellekt düşərgəsində 60 namizəd arasından seçilən 3 iştirakçıdan biri','Shaki · One of three selected from 60 applicants for the AI camp')),
        Document(9,'certificate',90,'Greentech III',
                 t('Az2 komandası ilə startap və innovasiyalar yarışında iştirak','Startup and innovation competition with team Az2')),
        Document(3,'certificate',0,'CreArt',t('Mədəniyyət Klubları Şəbəkəsində liderlik və təşkilati dəstək · 19 mart 2026','Leadership and organizational support in the cultural clubs network · March 19, 2026')),
        Document(16,'certificate',90,t('Bizim şəhərlər: Gənclərin baxışı','Our Cities Through the Eyes of Youth'),
                 t('Gənclər düşərgəsində iştirak','Youth camp participation')),
        Document(6,'thanks',0,'ICF Azerbaijan Chapter',t('2025-ci ildə kommunikasiya və marketinq komandasında könüllü fəaliyyət','Volunteer social media manager on the communications and marketing team in 2025')),
        Document(1,'thanks',0,t('Startap Günləri','Startup Days'),t('Təşkilati dəstək · 15–16 may 2026','Organizational support · May 15–16, 2026')),
        Document(11,'thanks',0,'SmartSolutions Hackathon 2026',t('Hakatonun təşkilinə dəstək','Support for hackathon organization')),
        Document(2,'thanks',0,'Game Summit 2026',t('Tədbirin keçirilməsinə töhfə','Contribution to the event')),
        Document(12,'thanks',0,'Bebras',t('Beynəlxalq informatika müsabiqəsinin finalının təşkilinə dəstək · 25 aprel 2026','Support for the international computing challenge finals · April 25, 2026')),
        Document(4,'thanks',0,t('AzTU · İctimai fəaliyyət','AzTU · Community involvement'),t('2025–2026-cı tədris ilində universitet həyatında fəal iştirak','Active participation in university life in the 2025–2026 academic year')),
        Document(7,'thanks',0,t('AzTU · Sosial media','AzTU · Social media'),t('Sosial media üçün yaradıcı məzmun və universitetin rəqəmsal imicinə töhfə','Creative content for university social media channels')),
        Document(8,'thanks',0,t('AzTU · Tədbirlərin təşkili','AzTU · Event organization'),t('Sosial və mədəni tədbirlərin təşkilində fəal iştirak','Organization of social and cultural events'))
    ]
