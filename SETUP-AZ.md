# Mövcud sananmirzayev.pages.dev saytına yeniləmə

Bu paket snnmrzyv/portfolio reposunun 20b95f0 versiyası əsasında hazırlanıb. Yeni Pages layihəsi yaratma. Domen, DNS və Vercel əmrlərinə ehtiyac yoxdur.

## 1. Kod

Mövcud VS Code layihəndə git status ilə saxlanmamış dəyişiklikləri yoxla. Əvvəlcə onları ayrıca saxla. Arxivdəki Portfolio-Cloudflare qovluğunun içini mövcud layihənin əsas qovluğuna köçür. Eyni adlı faylları yalnız lokal dəyişiklikləri müqayisə etdikdən sonra əvəz et. .git qovluğunu saxla. functions və dist eyni səviyyədə olmalıdır.

GitHub-a yükləməzdən əvvəl aşağıdakı ayarları et. Əvvəlki sayt D1 olmadan da statik açılır. Həqiqi müraciətləri qəbul etməzdən əvvəl hər iki ünvanla sınaq apar.

## 2. Cloudflare

[Dashboard](https://dash.cloudflare.com/) daxilində Storage & databases → D1 SQL Database → Create database ilə portfolio-db yarat. Workers & Pages → sananmirzayev → Settings → Bindings → Add → D1 database bölməsində ad olaraq dəqiq DB yaz və portfolio-db seç. Production üçün saxla. Cədvəllər ilk API sorğusunda yaranır.

Turnstile bölməsində Managed widget yarat. Hostname sahəsinə sananmirzayev.pages.dev yaz. Site key və Secret key dəyərlərini ayrı saxla.

[Brevo](https://app.brevo.com/) hesabında Transactional email xidmətini aktivləşdir, Senders bölməsində göndərən ünvanını təsdiqlə və SMTP & API bölməsində API key yarat. SMTP parolunu istifadə etmə. Göndəriş üçün provayderin təsdiqlədiyi ünvanı seç. Məktub göndərən domeni saytın domenindən ayrı ola bilər. Brevo təsdiqi və çatdırılma qaydaları tətbiq olunur.

Cloudflare Pages → sananmirzayev → Settings → Variables and Secrets bölməsində Production mühitinə bunları əlavə et.

|Ad|Növ|Dəyər|
|---|---|---|
|ADMIN_KEY|Secret|Parol menecerində yaratdığın ən az 32 təsadüfi ASCII simvolu, tövsiyə 48|
|TURNSTILE_SITE_KEY|Text|Açıq site key|
|TURNSTILE_SECRET|Secret|Turnstile secret key|
|BREVO_KEY|Secret|Brevo API key|
|FROM_EMAIL|Text|Brevo-da təsdiqlədiyin göndərən ünvanı|

Açarları koda, GitHub-a və ya çata yazma. ADMIN_KEY sadəcə səndə olmalıdır. Dəyişəndə yenidən deploy et. Admin açarı brauzerin yaddaşında yalnız cari səhifə açıq olarkən qalır. İstəsən hesabında uyğun Cloudflare Access siyasətini də ayrıca aktivləşdir. Preview mühitinə production bazasını və açarlarını bağlama.

Telegram istəyə bağlıdır. Öz botun üçün TELEGRAM_TOKEN (Secret) və TELEGRAM_CHAT əlavə etsən, şəxsi məlumat olmadan bildiriş gələcək. Botla söhbəti əvvəlcə başlat.

## 3. Yayımlama

Əsas branch main, Framework None, Build command boş, Output directory dist, Root boş. Repo kökündəki functions qovluğu avtomatik işlənir. Yalnız dist qovluğunu yükləmə.

VS Code terminalında layihənin əsas qovluğunda aşağıdakı əmrləri icra et.

~~~powershell
git status
git add .gitignore build.py seed.py dist functions SETUP-AZ.md README.md test.mjs
git diff --cached --stat
git commit -m "Add portfolio CMS, contact inbox and analytics"
git push origin main
~~~

GitHub-a bağlı başqa hostinqlər də avtomatik yenilənə bilər. Cloudflare-də deployment uğurla bitəndən sonra /admin/ ünvanını aç. Yeni dəyişənləri sonradan əlavə etsən, Deployments üzərindən yenidən deploy et.

## 4. Qəbul sınağı

1. https://sananmirzayev.pages.dev/api ünvanında enabled true olmalıdır. DB xətası varsa binding və Production mühitini yoxla.
2. https://sananmirzayev.pages.dev/admin/ aç, ADMIN_KEY ilə giriş et. Çıxış üçün Çıxış düyməsini bas.
3. Əlaqə bölməsində sınaq müraciəti yarat. Müraciətlərdə qeydi aç. Hər ünvanın statusu ayrıdır. Servis qəbul etdi yalnız Brevo-nun sorğunu qəbul etdiyini göstərir. Hər iki poçtun Inbox və Spam qovluqlarını, Brevo Transactional Logs bölməsini yoxla. Xətada konfiqurasiyanı düzəlt, sonra Yenidən göndər seç. Yalnız failed və pending yenidən göndərilir. Sending vəziyyətində kəsilmiş sorğunu əvvəlcə Brevo-da yoxla.
4. Cavab yaz cihazın poçt proqramını açır. Status əl ilə dəyişdirilir. CSV yalnız filtrdəki müraciətləri saxlayır.
5. Bloq → Əlavə et. Hər iki dildə mətn yaz. Qaralama görünmür. Yayımla seçib saxlayanda səhifəni yenilə. İngiliscə mətn boşdursa AZ versiyası göstərilir.
6. CV generatorunda bölmələri seç, AZ və ya EN düyməsinə bas, çap dialoqunda Save as PDF seç. Dinamik CV brauzerdə hazırlanır, statik PDF fayllarını dəyişmir. Profil, sənəd, təcrübə və layihə dəyişəndə açıq saytdakı CV düyməsi də çap dialoqunu açır.
7. Analitika son 30 UTC gününü göstərir. Brauzer sayımı localStorage əsasında təxminidir. IP və mesajlar analitikada saxlanılmır. Statistikaya botlar təsir edə bilər. Bu daxili sayğacdır.

## Saxlama və məxfilik

İki ünvan functions/api.js faylının əvvəlindədir. Hər birinə ayrıca məktub göndərilir. Reply-To müraciət edənin ünvanıdır. Forma D1, Brevo və Turnstile sazlanandan sonra görünür. Müraciətlər silinənədək D1-də qalır. E-poçt nüsxələri ayrıca silinməlidir. Sənəd, şəkil və CV üçün yalnız ictimai material yüklə. Şəkillər D1-də ayrıca saxlanır. 1,5 MB limit var. Siyahıdan silmək şəkli, əvvəlki HTML-i və ya Git tarixçəsini silmir. Panel dəyişiklikləri statik saytın üzərində göstərilir. API əlçatmaz olsa, statik versiya göstərilir. Şəxsi məlumatları tam çıxarmaq üçün orijinal faylları da yenilə.

Paneldən edilməyən mətn dəyişiklikləri üçün py build.py və py verify.py işlət. build.py həm də dist/base.js yaradır. D1-də eyni identifikator üzrə redaktə varsa o üstün tutulur. Node 24 ilə node test.mjs sınaqları lokal SQLite və imitasiya olunmuş poçt xidməti ilə işləyir.
