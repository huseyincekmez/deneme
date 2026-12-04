# Kabul oturumu 02 – 2026-12-04
Kaynak: V65.1 HTML, V64.1 ALL/B1, V64 A1/A2. Beş kaynak SHA256 envanterle eşleşti. GitHub başlangıç belgeleri ve yedi adım kuralı okundu.
Hedef alt maddeler: 07.19 Dikte, 07.18 Dinle ve işaretle, 02.5 ses ve konuşma, 14.3 Almanca ses ve PDF erişimi. Bu dört satırın yalnızca ana ders ve karma tekrar sesli soru erişimi kapsamı işlendi; tamamı kapanmadı.

## 7 adım ve kanıt
1. Özgün hedefler ve iki format yükümlülüğü belirlendi.
2. V57 ders listesi, V65.1 HTML exercise data-id, data-say, ses-dizini.json, PDF cilt içindekiler ve cevap anahtarı eşlendi. 90 ana dersin 195 özgün sesli sorusu: 108 dikte, 87 diğer dinleme. 86 karma tekrar sorusu gerçek kaynak sorunun prompt ve ses metnine eşlendi; HTML MIX kimlikleri benzersiz. TOPLAM 281 soru konumu.
3. PDF metinlerinde başka birinden okumasını isteme veya HTML sesini kullanma talimatı vardı; HTML print-only açıklamaları da eskiydi. İlk eşleştirmede 3 birleşik PDF/cilt sayfa numarası referans farkı, 1 cevap metninde E-Mail satır bölünmesi ve 86 karma tekrar ayrı tespit edildi. Sayfa referansı farkları dışında metin eşitliği, satır bölünmesi ve karma sorularda tam prompt/ses eşleşmesi doğrulandı. 281/281 eşleşti. Dosya yolu ve ses indeksi eşleşmesi, fonetik doğruluk kanıtı değildir.
4. Her PDF soru konumunda eski iki satır kaldırıldı; aynı alana ataç işaretli MP3 eki ve "Ataç ekini aç ve MP3'ü dinle. Açılmıyorsa eki kaydet, oynat." yazıldı. Dosya adları soru kimliği içerir, cevap içermez. A1 95, A2 93, B1 93, birleşik 281 (562 fiziksel yeni PDF eki). HTML'nin 281 print-only açıklaması güncellendi, ses düğmeleri değişmedi. İlk toplu işlem ZIP üretildikten sonra zaman aşımına uğradı; bağımsız ZIP doğrulaması ve dört ayrı PDF çalıştırması başarılı.
5. PDF gerçek renderer ile değişen 426 sayfa önce/sonra karşılaştırıldı; örnek A1 s.7 görseli incelendi. Ekler PDF'den çıkarılıp SHA256 ile kaynak MP3'lere karşılaştırıldı (562/562). 192 farklı MP3 soundfile ile gerçek PCM çözümleme: 192/192, 491.78 saniye, 0 hata. PDF okuyucuda tıklama/oynatma doğrulanmadı. Yönetilen Chromium politikasında URLBlocklist=* ve AudioCaptureAllowed=false saptandı; önceki ERR_BLOCKED_BY_ADMINISTRATOR engeli geçerli, atlatılmadı. Gerçek HTML işlevi ve fonetik açık.
6. 426 düzenlenen sayfada hedef alan dışı farklı piksel 0; 4456 diğer sayfanın metni birebir aynı. Tüm PDF bağlantıları, yer imleri, eski dosya eki baytları ve sayfa sayısı korundu. 8036 HTML soru kimliği, bütün soru ses düğmeleri, script metinleri, görsel src listesi eşit. ZIP 7791/7792 dosya bayt eşit, tek fark ana HTML açıklamaları; tüm ZIP girişleri okundu, CRC başarılı. HTML çalışma zamanı regresyonu açık.
7. 281 konumda somut erişim düzeltmesi tamamlandı, ancak dört kapsamlı alt madde tüm koşullarıyla kapanmadı. 0/325 tam kabul, 0/18 ana başlık. 318 doğrulama açık, 7 düzeltme/inceleme açık; dört satırda kısmi ilerleme var. Sayılar içerik tamamlanma yüzdesi değildir.

## Konum kapsamı
| Seviye | Dikte | Diğer ana dinleme | Karma dinleme | PDF yeni ek | Değişen sayfa |
|---|---:|---:|---:|---:|---:|
| A1 | 38 | 29 | 28 | 95 | 70 |
| A2 | 35 | 29 | 29 | 93 | 71 |
| B1 | 35 | 29 | 29 | 93 | 72 |
| ALL | 108 | 87 | 86 | 281 | 213 |
Örnek: A1 s.7 / ALL s.27 START-26, START-27, START-28; A1 s.20 / ALL s.40 A1-MARKT-33. Her konum için soru kimliği, PDF sayfası, ALL sayfası, cevap anahtarı sayfası, metin, MP3 yolu, SHA256, yerleşim koordinatları ve sayfa piksel testleri ayrıntılı denetim JSON'unda kayıtlı.

## Güncel teslim dosyaları
| Dosya | SHA256 |
|---|---|
| Almanca_V65_2_Sesli_HTML.zip | 82f9302b536661e2a609c1a1291d9961434fcec9bb7831c048e15cd834d71293 |
| Almanca_V64_2_A1.pdf | fed37bae65ce0925421587d59a60cd924f5b2b7d240c84286d01f420cbb9f7e7 |
| Almanca_V64_2_A2.pdf | 3d78d0d7b450737ebb4d068a059aa0ff22070a046ddd4637ae32cf5ccac1cb4d |
| Almanca_V64_2_B1.pdf | 0ed99a78484527d85031c40a98633f43a49c7c9da95ef01af34bad3e11449962 |
| Almanca_Cumle_Motoru_V64_2_Ana_Kitap.pdf | 1e909f58e69080d3a3e51679837ba0bf78bc7430c105dc145a10a6a3d1b47018 |
| Almanca_Kabul02_Denetim.json | b488ad23bb7cad68fef0115b059878fe0ee2cdeac91a3ea7a9cf279ea4d4d954 |
Büyük dosyalar GitHub'a yüklenmedi; sohbet teslimi. V65.2 ZIP ana HTML adı V65 olarak korunur. Önceki sürüm geri dönüş tabanı olarak korunur.
## Açık kalan
PDF okuyucu MP3 eki açma/oynatma, tam HTML gerçek tarayıcı testi, fonetik, diğer ek alıştırma bölümlerinin dikte/ses kapsamı, yavaş/doğal hız ve pedagojik dağılım açık. Sıradaki çalışma aynı alt maddelerin kalan kapsamını gerçek kaynaklarda doğrulamalı; yönetici engelini atlatmamalı. 60 günlük pilot ve bağımsız editör açık.
