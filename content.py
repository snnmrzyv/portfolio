from additions import portfolio
linkedin='https://www.linkedin.com/in/senan-mirzeyev/'
github='https://github.com/snnmrzyv'
play='https://play.google.com/store/apps/details?id=com.elitsolutions.supautism'
radio='https://www.linkedin.com/posts/senan-mirzeyev_avtofm-startap-bookloop-activity-7532473495033634818-uEYK'
def content(en):
    def tr(a,b): return b if en else a
    name=tr("Sənan Mirzəyev","Sanan Mirzayev")
    city=tr("Bakı, Azərbaycan","Baku, Azerbaijan")
    uni=tr("Azərbaycan Texniki Universiteti","Azerbaijan Technical University")
    degree=tr("Mexatronika və robototexnika mühəndisliyi","Mechatronics and Robotics Engineering")
    nav=list(zip(('about','skills','projects','experience','awards','contact'),tr(['Haqqımda','Bacarıqlar','Layihələr','Təcrübə','Mükafatlar','Əlaqə'],['About','Skills','Projects','Experience','Awards','Contact'])))
    bio=tr('Veb-platformalar, istifadəçi yönümlü interfeyslər və süni intellekt əsaslı həllər hazırlayıram.','I build web platforms, design interfaces around user needs and develop AI-powered solutions.')
    story=[
      tr("Mən Sənan Mirzəyevəm. İdeyanın formalaşmasından ilk işlək versiyaya qədər məhsulun bütün mərhələlərini idarə edirəm.","I’m Sanan Mirzayev. I lead the process of building a digital product, from shaping the idea to delivering the first working version."),
      tr("SupAutism-də valideynlərin övladlarının inkişafını izləməsi, BookLoop-da isə tələbələrin kitab paylaşması üçün həllər üzərində işləyirəm. Hər iki layihədə əvvəlcə istifadəçinin nə etmək istədiyini və ona nəyin mane olduğunu araşdırıram.","At SupAutism, I work on ways for parents to follow their child’s development. At BookLoop, I help students share books. In both projects, I start by finding out what users want to do and what gets in their way."),
      tr("AzTU-da tələbələrə Figma və UI/UX dizaynını öyrədir, süni intellekt üzrə praktiki məşğələlər və hakatonlar təşkil edirəm.","At AzTU, I teach Figma and UI/UX design and organize hands-on AI sessions and hackathons for students.")
    ]
    skills=[
      ('code',tr('Proqramlaşdırma dilləri','Programming languages'),['PHP','JavaScript','Python','C','C++ (MinGW-w64/MSYS2)','HTML5','CSS3']),
      ('layers',tr('Freymvorklar və kitabxanalar','Frameworks and libraries'),['Laravel','Livewire','Alpine.js','Tailwind CSS','Filament Shield']),
      ('database',tr('Verilənlər bazası və backend','Databases and backend'),['MySQL','SQLite',tr('Laravel ilə backend hazırlığı','Laravel backend development'),tr('API inteqrasiyası','API integration'),'Nginx','EnvKit']),
      ('pen',tr('Alətlər və dizayn','Tools and design'),['Git','GitHub','GitHub CLI','VS Code',tr('Figma (UI/UX və prototipləmə)','Figma (UI/UX and prototyping)'),'AutoCAD','ArchiCAD']),
      ('nodes',tr('Süni intellekt və məhsul','AI and product development'),tr(['Prompt mühəndisliyi','RAG iş axınları (NotebookLM)','Süni intellektlə veb və məhsul hazırlığı','Maşın öyrənməsi','UI/UX dizaynı və təlimçilik','Rəqəmsal məhsulların hazırlanması','Proqram arxitekturası'],['Prompt engineering','RAG workflows (NotebookLM)','AI-powered web and product development','Machine learning','UI/UX design and training','Digital product development','Software architecture']))
    ]
    projects=[
       dict(id="supautism",title="SupAutism",alias="SupportA",status=tr("Yayımlanmış məhsul","Published product"),
        lead=tr("Autizm spektrində olan uşaqlar və onların valideynləri üçün rəqəmsal dəstək platforması.","A digital support platform for children on the autism spectrum and their parents."),
        quote=tr("Autizm problem deyil, fərqli bir dildir.","Autism is not a problem, it’s a different language."),
        problem=tr("Valideynlər övladlarının inkişafını izləmək, gündəlik məşğələləri planlaşdırmaq və suallarına vaxtında cavab almaq istəyirlər.","Parents need a way to follow their child’s development, plan daily activities and get timely answers to questions."),
        solution=tr("SupAutism inkişafı ATEC əsasında izləməyi gündəlik fəaliyyət planı ilə birləşdirir. Süni intellekt əsaslı çatbot günün istənilən vaxtı sualları cavablandırır.","SupAutism combines ATEC-based progress tracking with a daily activity plan. An AI chatbot gives families access to digital support around the clock."),
        tech=tr("Mobil tətbiq, veb-platforma və süni intellekt əsaslı çatbot.","Mobile app, web platform and AI chatbot."),
        role=tr("Təsisçi və layihə rəhbəri.","Founder and product lead."),
        result=tr("Layihə Gənclər Fondunun “Rəqəmsal” müsabiqəsində 4 200 AZN qrant qazandı. Tətbiq Google Play-də yayımlandı.","The project received a 4,200 AZN grant in the Youth Foundation’s Digital competition. The app was published on Google Play."),
        url=play,link=tr("Google Play-də bax","View on Google Play")),
       dict(id="bookloop",title="BookLoop",status=tr("Aktiv inkişafda","Active development"),
        lead=tr("Tələbələr arasında kitab mübadiləsi və BookPoints dövriyyəsi üçün veb-platforma.","A web platform where students exchange books using BookPoints."),
        quote=tr("Dövriyyəni tələbələr yaradır.","Students keep books in circulation."),
        problem=tr("Bir tələbənin artıq oxuyub bitirdiyi kitabı başqa bir tələbə axtarır. Onların bir-birini tapması və mübadiləni davam etdirməsi üçün ortaq məkan lazımdır.","A book one student has finished may be exactly what another is looking for. They need a shared place to find each other and keep exchanging books."),
        solution=tr("BookLoop fiziki kitabların paylaşılmasını BookPoints sistemi ilə əlaqələndirir. Tələbələr platformada kitab paylaşır və mübadilədə xallardan istifadə edirlər.","BookLoop connects physical book sharing with a points system. Students share books and use BookPoints to make exchanges."),
        tech="Laravel, Blade, Livewire, Alpine.js, Tailwind CSS, JavaScript, Git, GitHub.",
        role=tr("Həmtəsisçi və front-end proqramçı. UI/UX dizaynı və interfeysin backend ilə inteqrasiyası üzərində işləyirəm.","Co-founder and front-end developer. I work on UI/UX design and connect the interface to the backend."),
        result=tr("Komandamız platformanı 12-ci Bakı Beynəlxalq Kitab Sərgisində təqdim etdi. Məhsulun hazırlanması davam edir.","Our team presented the platform at the 12th Baku International Book Fair. Development continues."),
        url=radio,link=tr("AvtoFM-də BookLoop haqqında","BookLoop on AvtoFM")),
       dict(id="caspian",title="CaspianGuard AI",status=tr("Sistem arxitekturası","Architecture design"),
        lead=tr("Ekoloji riskləri xəritədə göstərən süni intellekt əsaslı sistemin arxitekturası.","An AI system architecture for mapping environmental risks."),
        problem=tr("Ekoloji riskləri qiymətləndirərkən onların hansı ərazilərdə cəmləndiyini görmək vacibdir.","Understanding environmental risk means knowing where it is concentrated."),
        solution=tr("Süni intellektlə aparılan təhlilin nəticələrini xəritədə göstərmək üçün sistemin arxitekturasını hazırladım.","I designed a system architecture that connects AI analysis with a map of environmental risks."),
        tech=tr("Süni intellekt və coğrafi xəritələmə.","AI and geospatial mapping."),
        role=tr("Sistem arxitekturasının layihələndirilməsi.","System architecture design."),
        result=tr("2026-cı ilin aprelində sistemin arxitekturası hazırlandı.","The architecture was designed in April 2026.")),
       dict(id="receipt",title="Digital Receipt",alias=tr("Rəqəmsal qəbz sistemi","Digital receipt system"),status=tr("Konsept","Concept"),
        lead=tr("POS məlumatlarından rəqəmsal qəbz yaratmaq üçün planlaşdırılan SaaS platforması.","A proposed SaaS platform for generating digital receipts from point-of-sale data."),
        problem=tr("Kağız qəbzləri saxlamaq və lazım olanda tapmaq çətindir.","Paper receipts are easy to lose and hard to retrieve when needed."),
        solution=tr("Plan POS sistemindən satış məlumatlarını API vasitəsilə alıb istifadəçi üçün elektron qəbz yaratmaqdır.","The proposed service would retrieve sales data through a POS API and generate an electronic receipt for the customer."),
        tech="Next.js, TypeScript, Tailwind CSS, shadcn/ui, Prisma ORM, SQLite, POS API.",
        role=tr("Məhsul konseptinin və ilkin texnologiya planının hazırlanması.","Product concept and initial technology planning."),
        result=tr("İlkin konsept və texnologiya seçimi hazırlanıb. Məhsul hələ istifadəyə verilməyib.","The concept and proposed stack are defined. The product has not been launched.")),
       dict(id="tickets",title=tr("Rəqəmsal qeydiyyat və biletləmə","Digital registration and ticketing"),status=tr("Hazırlanıb","Developed"),
        lead=tr("AzTU TEC tədbirləri və İdeOn düşərgəsi üçün qeydiyyat, layihə qəbulu və biletləmə sistemləri.","Registration, project submissions and tickets for AzTU events and the IdeOn camp."),
        problem=tr("Təşkilatçılar tədbirə qeydiyyatı, komandaların layihə təqdimatlarını və bilet verilməsini əlaqələndirməlidirlər.","Organizers need to coordinate attendee registrations, team submissions and ticket distribution."),
        solution=tr("AzTU TEC tədbirləri üçün rəqəmsal biletləmə və qeydiyyat axınları, İdeOn üçün isə qeydiyyat və layihə təqdimetmə portalı hazırladıq.","We developed registration and ticketing workflows for AzTU events and a portal for IdeOn participants to register and submit projects."),
        tech=tr("Veb-portal, rəqəmsal qeydiyyat formaları və elektron biletləmə.","Web portal, online registration forms and digital ticketing."),
        role=tr("AzTU TEC Rəqəmsallaşma komandasının üzvü, İdeOn layihəsinin rəhbəri və koordinatoru.","Member of the AzTU digitalization team and project lead and coordinator for IdeOn."),
        result=tr("İştirakçı qeydiyyatı, layihə qəbulu və elektron bilet verilməsi üçün rəqəmsal sistemlər hazırlandı.","The team built digital systems for attendee registration, project submissions and ticket distribution."))
    ]
    projects=portfolio(projects,tr)
    roles=[
      (0,tr('AzTU TGT · İnnovasiya və Rəqəmsal İnkişaf Departamenti','AzTU Student Youth Organization · Innovation and Digital Development Department'),tr('Sədr','Chair'),tr('Dekabr 2025 – hazırda','December 2025 – present')),
      (0,tr('AzTU Tələbə Elmi Cəmiyyəti (TEC)','AzTU Student Scientific Society (TEC)'),tr('İdarə Heyətinin və Rəqəmsallaşma komandasının üzvü','Board member and digitalization team member'),tr('Tələbələr və universitet tədbirləri üçün rəqəmsal həllər hazırlayıram.','I build digital tools for students and university events.')),
      (0,tr('İdeOn · Gənclərin İnnovasiya və Liderlik Düşərgəsi','IdeOn · Youth Innovation and Leadership Camp'),tr('Layihə rəhbəri və koordinator','Project lead and coordinator'),''),
      (0,tr('AzTU İnkubasiya Mərkəzi','AzTU Incubation Center'),tr('Təşkilati dəstək komandasının rəhbəri','Organizational support team lead'),''),
      (0,'Game Station',tr('Sədr','Chair'),''),
      (1,tr('UI/UX dizaynı və Figma','UI/UX design and Figma'),tr('Təlimçi','Instructor'),tr('Tələbələrə interfeys dizaynının əsaslarını və Figma-da prototip hazırlamağı öyrədirəm.','I teach students the basics of interface design and how to build prototypes in Figma.')),
      (1,'SOCAR',tr('Sosial və korporativ layihələr üzrə könüllü','Social and corporate projects volunteer'),tr('Tədbirlərin hazırlığında, logistika və koordinasiya işlərində iştirak etmişəm.','I supported event preparation, logistics and coordination.')),
      (1,'ICF Azerbaijan Chapter',tr('Marketinq komandasında könüllü','Marketing volunteer'),tr('2025-ci ildə sosial media meneceri kimi fəaliyyət göstərmişəm.','I volunteered as a social media manager in 2025.')),
      (1,tr('AzTU · İctimai fəaliyyət','AzTU · Community engagement'),tr('Tədbirlərin təşkili və sosial media','Event organization and social media'),tr('Universitetin sosial media kanalları üçün məzmun hazırlamış, “Startap Günləri”, “SmartSolutions Hackathon 2026” və “Bebras” finalının təşkilinə dəstək vermişəm.','I created content for the university’s social media channels and supported Startup Days, SmartSolutions Hackathon 2026 and the Bebras finals.'))
    ]
    awards=[
      (0,'AI in Healthcare 2026',tr('Azərbaycan və Qafqaz üzrə 1-ci, dünyada 21-ci yer','1st in Azerbaijan and the Caucasus, 21st worldwide'),tr('Daşkənd, Özbəkistan · CAU Tech Hack. Az2 komandasında Nihad Əliyev, Mənsumə Qarayeva və Rafael Qurbanovla birlikdə 48 saatlıq hakatonda dizayner kimi iştirak etdim.','Tashkent, Uzbekistan · CAU Tech Hack. I designed for team Az2 alongside Nihad Aliyev, Mansuma Garayeva and Rafael Gurbanov in the 48-hour hackathon.')),
      (0,'Engage 2 Hackathon',tr('Beynəlxalq iştirak','International participation'),tr('Zaqreb, Xorvatiya · Oktyabr 2026 · Az2 komandası','Zagreb, Croatia · October 2026 · Team Az2')),
      (0,tr('AzTU Startap Günləri II','AzTU Startup Days II'),tr('1-ci yer · TibbX','1st place · TibbX'),tr('Dizayner · Dekabr 2025','Designer · December 2025')),
      (0,tr('AzTU Startap Günləri III','AzTU Startup Days III'),tr('2-ci yer · Youth.az','2nd place · Youth.az'),tr('Komanda rəhbəri və dizayner · 23–24 yanvar 2026','Team lead and designer · January 23–24, 2026')),
      (0,'HackCotton  /  ASAN Yaşıl Dünya',tr('Hər iki yarışda 4-cü yer','4th place in both competitions'),tr('Az2 komandası','Team Az2')),
      (0,tr('Az2 ilə digər yarışlar','Other competitions with Az2'),tr('Komanda ilə iştirak','Team participation'),tr('TransportTech Hackathon, SmartSolutions Hackathon, GəncVİZYON İdeathon, DataThon (dekabr 2026) və ADY AI Challenge (maşın öyrənməsi, Pandas).','TransportTech Hackathon, SmartSolutions Hackathon, GəncVİZYON Ideathon, DataThon (December 2026) and ADY AI Challenge (machine learning, Pandas).')),
      (1,'SupAutism',tr('4 200 AZN qrant','4,200 AZN grant'),tr('Gənclər Fondunun “Rəqəmsal” qrant müsabiqəsi','Youth Foundation’s Digital grant competition')),
      (1,'FlowBakh',tr('3 000 AZN qrant','3,000 AZN grant'),tr('AzTU TEC · Nihad Əliyev və Mənsumə Qarayeva ilə','AzTU Student Scientific Society · with Nihad Aliyev and Mansuma Garayeva')),
      (1,'MIT Academy',tr('Təqaüd','Scholarship'),tr('Front-end proqramlaşdırma üzrə təqaüd proqramı','Front-end development scholarship program')),
    ]
    return locals()
