**Cloudflare versiyası üçün əvvəlcə SETUP-AZ.md oxu. Tam funksionallıq üçün dist və functions birlikdə yayımlanır.**

# Sənan Mirzəyev · Portfolio

Azərbaycan və ingilis dillərində şəxsi portfolio. Səhifələr, Inter şriftləri, sənədlər, şəkillər və CV-lər bu qovluqdadır.

## VS Code-da açmaq

1. ZIP-i tam çıxar. VS Code-da **File → Open Folder** ilə içində bu README olan qovluğu seç.
2. **Run and Debug** menyusundan **Portfolio — Chrome** və ya **Portfolio — Edge** seç. Uyğun brauzer kompüterində quraşdırılıbsa, **F5** ilə aç.
3. Birbaşa baxmaq üçün fayl menecerindən `dist/index.html` faylına iki dəfə kliklə. İngilis versiyası `dist/en/index.html` faylıdır.

Hazır sayta baxmaq üçün Node.js, Python, paket quraşdırılması və internet lazım deyil. GitHub, LinkedIn, demo və digər xarici keçidlər üçün internet bağlantısı lazımdır.

## Canlı önbaxış

VS Code-da Live Server artıq quraşdırılıbsa, **Go Live** düyməsini sıx. Layihədə serverin əsas qovluğu `dist` olaraq seçilib.

Python 3 quraşdırılıbsa, Windows-da layihənin əsas qovluğundan terminalda bu əmri də işlədə bilərsən.

```powershell
py -m http.server 5500 --bind 127.0.0.1 --directory dist
```

Brauzerdə [lokal səhifəni](http://127.0.0.1:5500/) aç. Serveri **Ctrl+C** ilə dayandır. macOS və Linux-da `py` yerinə `python3` istifadə et.

Layihələrdə **Keçidi kopyala** veb-server üzərindən işləyir. Faylı birbaşa açanda kompüterdəki şəxsi qovluq yolu paylaşılmasın deyə düymə gizlənir. Lokal serverin ünvanı yalnız həmin kompüterdə işləyir.

## Fayllar və dəyişikliklər

| İstədiyin dəyişiklik | Fayl və ya qovluq |
| --- | --- |
| Hazır AZ və EN səhifələri | `dist/index.html`, `dist/en/index.html` |
| Rənglər, ölçülər, mobil menyu və ümumi tərtibat | `dist/style.css` |
| Kartlar, loqolar, filtrlər və sənəd qalereyası | `dist/portfolio.css` |
| Animasiya, tema və menyu | `dist/app.js` |
| Axtarış, layihə pəncərələri, sənədlər və kopyalama | `dist/portfolio.js` |
| Loqolar, təqdimat fotoları, sənədlər | `dist/assets/logos`, `dist/assets/photos`, `dist/assets/awards` |
| Bioqrafiya, bacarıqlar, təcrübə, əsas layihələr və mükafatlar | `content.py` |
| Əlaqə, əlavə layihələr, GitHub ünvanları, sənədlərin adları və sırası | `additions.py` |
| Səhifə şablonları | `build.py`, `sections.py` |
| CV mətnləri və dizaynı | `resume.py` |

Sürətli redaktə üçün hər iki HTML faylını dəyişə bilərsən. Uzunmüddətli yeniləmələr üçün Python fayllarındakı iki dilli mətnləri dəyişmək daha rahatdır. `tr(...)` və `t(...)` funksiyalarında birinci mətn azərbaycanca, ikinci isə ingiliscədir.

**Vacib** — `build.py` yenidən işlədikdə hər iki HTML faylını və favikonu əvəz edir. Birbaşa HTML-də etdiyin dəyişiklikləri əvvəlcə şablonlara köçür. CSS, JavaScript, fotolar və PDF-lər bu əmrlə dəyişmir. `dist` qovluğunu silmə. Statik faylların əsli həmin qovluqdadır.

## Səhifələri yenidən yaratmaq

Layihənin əsas qovluğunda Python 3.10 və ya daha yeni versiya ilə aşağıdakı əmrləri işə sal. Saytın yaradılması və yoxlanması yalnız Python-un standart kitabxanasından istifadə edir.

```powershell
py build.py
py verify.py
```

Layihə əlavə edərkən `additions.py` faylında unikal identifikatoru `CATEGORIES` siyahısına daxil et. Loqo varsa, `LOGOS` bölməsinə və `dist/assets/logos` qovluğuna əlavə et. Loqo yoxdursa, `dist/assets/tickets.svg` nümunəsinə uyğun 800 × 400 ölçülü SVG-ni layihənin identifikatoru ilə adlandır və `dist/assets` qovluğuna qoy.

Sənəd əlavə etmək üçün `documents()` siyahısına yeni `Document` sətri yaz. Yeni şəkli `dist/assets/awards` qovluğunda həmin sıra nömrəsi ilə, məsələn `17.jpeg` adıyla saxla. Şəklin istiqamətinə görə 0, 90 və ya -90 seç. Şəkil faylı olduğu kimi qalır.

## CV-ni dəyişmək

Öz PDF-lərini `dist/assets/Sanan-Mirzayev-CV-AZ.pdf` və `dist/assets/Sanan-Mirzayev-CV-EN.pdf` adları ilə saxlamaq kifayətdir. Hər dil öz CV-sini açır. Hazır paketdə məlumatlardan tərtib olunmuş birsəhifəlik CV-lər var.

CV mətnini `resume.py` faylında dəyişərək PDF-ləri yenidən yaratmaq istəsən, bu əmrlərdən istifadə et. İkinci əmr mövcud iki PDF-i əvəz edir.

```powershell
py -m pip install reportlab==4.4.10
py resume.py
```

Şriftlər və lisenziya `source-fonts` qovluğundadır.

## Onlayn yerləşdirmək

Statik hostinqə `dist` qovluğunun içindəkiləri olduğu kimi köçür. Daxili ünvanlar nisbidir. Layihə keçidi nümunələri `#youth`, `#bookloop` və `#tibbx`, sənədlər bölməsinin keçidi isə `#awards-2` şəklindədir.

Saytı hamı üçün açdıqda telefon, e-poçt, CV-lər, sertifikatlar və onların orijinal şəkilləri də əlçatan olacaq. Yayımdan əvvəl bunları nəzərdən keçir. Şəxsi saxlamaq istədiyin sənədi həm siyahıdan, həm də hostinqə yüklənən qovluqdan çıxar.

## Məlumat mənbələri

- [GitHub layihələri](https://github.com/snnmrzyv)
- [Youth.az və komanda](https://incubator.az/startuplar/youth-az/)
- [AzTU Startap Günləri II](https://incubator.az/startap-gunleri/startap-gunl%C9%99ri-ii/)
- [AzTU Startap Günləri III](https://incubator.az/startap-gunleri/startap-gunl%C9%99ri-iii/)
- [Az2 komandası](https://incubator.az/startuplar/az2/)
- Şəxsi portfolio məlumatları, diplom, sertifikatlar, təşəkkürnamələr və təqdimat materialları.
