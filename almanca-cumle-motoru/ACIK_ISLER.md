# Kalan 15 iş grubu (kabul takip listesi)
Her grup AÇIK; alt işlemler tamamlanmış olabilir. Kapanış için kaynak sürüm, alt madde ID, PDF sayfa, HTML öğe/işlev, test komutu/sonucu, tarih, kanıt dosyası/hash ve varsa bağımsız kontrol zorunlu. Bir başlığın yüzde hesabı = iki formatta geçerli doğrulanmış alt maddeler / tüm uygulanabilir kilitli alt maddeler. Kapsamı onaysız küçültme.

| ID | İş | Önceki kazanım | Somut kapanış işi | İlgili başlık |
|---|---|---|---|---|
| I01 | Dil doğruluğu | V62 22 düzeltme kuralı, HTML 112/PDF 33 değişiklik | Tüm Almanca/Türkçe ve soru/cevaplar, HTML'ye özel kalan 6 kural PDF uyumu | 4,5,9,13,14 |
| I02 | Kelime kartı | 2740 yapısal kayıt | Artikel, çoğul, çekim, anlam, seviye, benzersizlik ve örnek denetimi | 10,12 |
| I03 | Telaffuz/ses | 7664 teknik MP3, ses dizini | Metin eşleşmesi, fonetik, Türkçe yaklaşık okunuş, ses oynatma | 2,10,14 |
| I04 | Mikrofon/konuşma | 90 panel, 180 ses bağlantısı | Gerçek mikrofon kayıt/oynatma, ses tanıma, gerçek fonetik değerlendirme; transkript benzerliği fonetik değildir | 2,15 |
| I05 | Görseller | V65 106 tekil dosya, 1168 referans kayıpsız | Bütün görüntüleri gerçek sayfa ve mobil/masaüstünde incele; sayfa 635 ve 11 kesişim; düzelt | 14,17 |
| I06 | Kalıcı kayıt | İzole algoritma, birleşik yedek | Gerçek tarayıcı kapat/aç, hata defteri, tekrar, yedek geri yükleme, önceki kayıtlar | 6,8,15,17 |
| I07 | Alıştırma çeşitliliği | 111 eski görev; V63 21/25 etiket, 90 ders >=12 etiket | 25 ayrı gerçek işlev, ders başına 12–16, her seviyeye uygun dağılım, cevap testleri | 7,16 |
| I08 | Öğrenme yöntemleri | 990 görünüm | 90×11 aşama, 90×6 yöntem içerik/işlev kanıtı; Four Strands gerçek denge | 1,2,6,18 |
| I09 | Hikâye bütünlüğü | 30 seviye grubu, 32 devam | 180 hikâye kronoloji, karakter, doğal iletişim; bağımsız ana uzunluk/CEFR | 3,4,5,12 |
| I10 | Sarmal öğrenme | 89 bağlam görevi | Her dersin 1 ana + 2–3 eski gramer hedefi, bağlam aktarımı ve tekrar | 8,13 |
| I11 | Oyunlaştırma | 5 oyun, 90 seçim | Alternatif sonlar, gerçek dallanma, puan/dağılım ve PDF karşılığı | 11 |
| I12 | Yanlış öğretim | 459 tekrar incelendi, 50 değişiklik | Özgün 11 yasak, kişi dengesi, gereksiz tekrar ve cevap sızıntısı | 12,16 |
| I13 | PDF/HTML eşitliği | Kaynak, ses eki, bağlantı doğrulama | İçerik ve işlev eşdeğerliği, 90×14 kontrol, tüm bağlantı/cevap/çevrimdışı, okuyucu testi | 17 |
| I14 | Bağımsız üretim | Öz değerlendirme, model cevap | Geçerli alternatif cevabı yanlış saymayan anlam/doğruluk/uygunluk/akıcılık ölçümü | 15 |
| I15 | Gerçek öğrenci | Ölçüm altyapısı | Bağımsız editör, pilot, 7/30/60 gün gerçek sonuç; süre dolmadan kapanmaz | 1,15,18 |

## Sıradaki icra
I06/I04/I13 için tam tarayıcı test engelini çöz. Bu engel olmadan yapılabilen dil ve içerik düzeltmeleri paralel değilse de sırayla yapılabilir. Kullanıcıyı tekrar tekrar aynı planla bekletme. Her oturum sonu gerçekten kapanan alt maddeyi yaz. Önceki V62–V66 planı iş dağılımıydı, kapanış garantisi değildi; V65'e kadar tam kapanış sağlanmadı.

## Alt madde düzeyi
15 iş grubunu ALT_MADDE_KABUL_MATRISI.md içindeki 325 takip satırına bağla. Bu matris ana takip kaydıdır. İş grubu, ilgili tüm alt satırları yedi kabul adımını tamamlamadan kapatılamaz. 318 doğrulama açık, 7 bilinen düzeltme/inceleme açık; bu ilk kayıt yeni test değildir. KILITLI_KURALLAR.md 13. maddede sıra bağlayıcıdır.

## Kabul 01 güncellemesi
I01: TR14–19 PDF kalıntısı ve PH01 iki formatta giderildi. V62 22 literal kuralının tamamında eski ifade eşleşmesi 0. Tüm dil denetimi açık. I03: tek okunuş kalıntısı giderildi, bütün fonetik açık. I06/I04/I13: Chromium açıldı fakat gerçek file:// navigasyonu ERR_BLOCKED_BY_ADMINISTRATOR, kayıt/mikrofon/ses/navigasyon doğrulanmadı. 15 iş grubundan yeni tam kapanan yok. İlgili kabul satırları 17.EK.01, 14.2, 17.EK.03; kanitlar/KABUL_01.md. V65.1/V64.1 adaylarında kaldığımız yer korunur.

## Kabul 02
I03/I07/I13: 281 soru konumunun PDF'de başka kişiye veya HTML'ye ihtiyaç duyan ses talimatı giderildi; 562 fiziksel ek, 192 tekil MP3 decode, 426 sayfa render ve HTML açıklama regresyonu başarılı. İlgili 07.19/07.18/02.5/14.3 satırlarında kısmi ilerleme. PDF okuyucu oynatma, HTML gerçek kullanım, ek bölümlerdeki ses kapsamı, fonetik/hız, 25 türün dağılımı açık. Yönetici URLBlocklist=* ve AudioCaptureAllowed=false; politika atlatılmayacak. I09: V58 rota verisinde 32 tek okuma kısa, birleşik 90/90 uzunluk kabulünün yerine geçmez; gerçek kaynak denetimi açık. 15 iş grubundan tam kapanan yok. kanitlar/KABUL_02.md.

## Kabul 03
I09: 32 kısa ana okuma iki formatta bütünleştirildi, 90/90 seçili ana okuma uzunluğu; 90+90 hikâye sayısı doğrulandı. 12.01–03 A1/A2/B1 dokuz statik sayısal satır KAPALI. Ana/yan hikâye pedagojik bağ ve kronoloji, CEFR/dil kalite açık. I13: A2 iki eksik okuma sayfası geri alındı, tüm eşitlik açık. 9/325, 316 açık (309+7), 0/15 iş grubu tamamen kapalı. Diğer 15 grup kapsamı korunur; sıradaki sayısal hedef 12.04–12.10 gerçek benzersiz kelime/görev/seviye kapsamı; 12.01–03 yeniden üretme, yalnız regresyon. Tam HTML ve PDF oynatma engeli açık. kanitlar/KABUL_03.md.


## Kabul 04 — güncel durum
Kabul 04 (2026-12-04): V65.4 HTML / V64.4 PDF. 14 yeni sayısal kabul (12.04 üç seviye, 12.05 A1/A2, 12.06–08 üç seviye); 23/325 kapalı (%7,08), 302 açık (294 doğrulama, 8 düzeltme). 12. başlık 23/28. 2740 ortak ID'li sözlük kartı üç cilt ve ALL, 5480 yeni MP3 eki; A1/A2'ye 60 mevcut rol kartı+ayrı anahtar ve 120 MP3 eki; 360 rol/tekrar bağlantısı düzeltildi. 5920/5920 statik kaynak render, 7789/7792 ZIP kaynakları eşit, CRC PASS, 8036 soru ID korundu. 90 beceri paneli, 180 dinleme, 270 konuşma, 30 tekrar. 9 sınavın veri/PDF eşleşmesi var, gerçek HTML runtime açık. B1 1726/1800 kesin eşleşme; 74 daha doğrulanmalı, gerçek eksik sayısı bilinmiyor. Ana ders ortalama 38,5/38,4/38,4 soru, A2/B1 yaklaşık 50/60 hedefi açık. Tarayıcı politikası, mikrofon, PDF okuyucu oynatma, dil ve fonetik ayrı açık. Kanıt: kanitlar/KABUL_04.md; matris: ALT_MADDE_KABUL_MATRISI.md.
**12. başlıkta açık 5 satır:** 12.05.B1, 12.09.A1, 12.09.A2, 12.09.B1, 12.10. Önce B1 eşlemesini derinleştir, ardından A2/B1 ders başı gerçek soru kapsamını artır; sınavları yetkili gerçek tarayıcıda çalıştırmadan kapatma. Diğer 297 satır ve önceki açık iş grupları devam ediyor.


## Kabul 05 — güncel durum
Kabul 05 (2026-12-04): V65.5 HTML / V64.5 PDF. 12.05.B1 ve 12.10 sayısal/statik kabul kapalı. 25/325 (%7,69), 300 açık (293 doğrulama,7 düzeltme); 12. başlık 25/28. Eski soru eşleşmeleri A1 2475/2275 farklı, A2 2292/2147, B1 2398/2247; B1 2247/2247 statik render. 675 mevcut görev derslere bağlandı, 391 yeni yazılı soru/model cevap/gerekçe; 90 rota A1 1227, A2 1500, B1 1800. 90/90 ders hedefi. HTML 8427 soru ID, 7791/7792 kaynak eşit, CRC ve Node sözdizimi PASS, 481/481 statik render. PDF 342 yeni fiziksel sayfa, 782 soru/782 model cevap konum doğrulaması, 2008 yeni link hedefi yapısal doğrulama, 7732 eski ses eki payload ve 3075 eski link korundu, hedef dışı piksel farkı 0. Önceki 23 kabulün kaynakları korundu; tam etkileşim regresyonu yapılmadı. 12.09 A1/A2/B1 gerçek sınav çalışma zamanı açık. Yönetilen tarayıcı politikası atlatılmadı; PDF okuyucu etkileşimi, ses, mikrofon, bağımsız dil/fonetik/pedagoji açık. Kanıt: kanitlar/KABUL_05.md; matris: ALT_MADDE_KABUL_MATRISI.md.
12. başlıkta 3 açık: 12.09.A1/A2/B1. Yetkili gerçek tarayıcıda sınavlar test edilmeden kapatma. 297 diğer alt madde açık; politika nedeniyle bloke olan işlere takılı kalmadan diğer gerçek içerik denetimleri sürdürülmeli.


## Kabul 06 — güncel durum
Kabul 06 (2026-12-04): V65.6 HTML / V64.6 PDF. 63 seviyeye özel gramer kartı (A0 9, A1 16, A2 19, B1 19), 54 özgün V42 örneği ve ders bağlantısı aynen korunarak kural, Türkçe, hata uyarısı, görev ve açıklamalı cevaplar eklendi. 60 statik müfredat içeriği kabul; 13. başlık 60/64. Açık: 13.A0.01 (ses/fonetik), 13.02.B1 (gerçek akıcılık), 13.03.B1 (otomatik kullanım), 13.SARMAL (90 ders ana+eski gramer hedefleri). Toplam 85/325 (%26,15), 240 açık (233 doğrulama,7 düzeltme), 12. başlık 25/28. 567/567 HTML alanı 66 sayfalık statik render; 1134/1134 PDF alanı, 64 yeni fiziksel sayfa, 448 yeni link hedefi, 34 yeni MP3 eki payload eşit, 17/17 MP3 PCM decode, 0 yeni sayfa geometrik çakışma. 7791/7792 ZIP kaynak aynı, 8427 soru ID, görseller/eski inline scriptler aynı; 6077 eski kapak dışı sayfa akışı, 7732 eski ses eki, 5083 eski link korundu; dört kapakta hedef dışı piksel farkı 0. Önceki 25 statik kabulün kaynakları korundu. Gerçek HTML/PDF okuyucu etkileşimi, 12.09 A1/A2/B1 sınav runtime, ses, mikrofon, bağımsız dil/fonetik/pedagoji açık. Yönetici politika URLBlocklist=* ve AudioCaptureAllowed=false atlatılmadı. Kanıt: kanitlar/KABUL_06.md; matris: ALT_MADDE_KABUL_MATRISI.md.
Sıradaki hedef 13.SARMAL: 90 ders için 1 ana ve 2–3 önceki hedefin gerçek içerik/uygulama eşlemesi. 13. başlıktaki üç canlı sesli kullanım ve 12.09 sınav testleri açık; diğer 233 açık takip satırı korunur.


## Kabul 07 — güncel durum
Kabul 07 (2026-12-04): V65.7 HTML / V64.7 PDF. 13.SARMAL statik öğretim içeriği kapalı; 90 dersin bir ana gramer + iki eski hedefi ve bağlama özel yeni görev/modeli iki formatta eşlendi. 86/325 (%26,46), 239 açık (232 doğrulama,7 düzeltme), 13. başlık 61/64, 12. başlık 25/28. 08.4 ve 17.05 kısmi. 900 HTML/1800 PDF alanı; 88 yeni fiziksel PDF sayfası, 994 link hedefi, 6141 önceki kapak dışı içerik akışı, 7766 eski ses eki, 5531 eski bağlantı, 8427 eski soru ID korundu; hedef dışı piksel farkı 0. 7791/7792 ZIP kaynağı aynı, CRC başarılı. Canlı etkileşim, öğrenci tekrarı, kalıcılık, fonetik ve bağımsız dil/pedagoji denetimi açık. 90 yeni görev soru motorunun 8427 kaydına dahil edilmedi; taslak otomatik kaydedilmez. Kanıt kanitlar/KABUL_07.md; güncel matris ALT_MADDE_KABUL_MATRISI.md.
Sıradaki: 09 Türkçe gramer köprüsü, 14.4/14.5 renkli hâl ve artikel ayrımı; 13.A0.01,13.02.B1,13.03.B1 ve 12.09 üç seviye gerçek işlev açık.


## Kabul 08 — güncel durum
Kabul 08 (2026-12-04): V65.8 HTML / V64.8 PDF. 09.1–09.5 ve 14.4–14.5 statik öğretim/tasarım kabulü, 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). 09. başlık 5/5; 14. başlık 2/9; 12. başlık 25/28, 13. başlık 61/64. 1/18 ana başlık kapalı. 11 bağlam örneği, 24 açıklamalı görev, ayrı hâl/artikel renk paleti, die Kosten çoğul kartı nötr. 190 eski PDF renk sayfası, 792 metin parçası, 198 değişen sayfanın renderında hedef dışı fark 0; 18 yeni fiziksel sayfa, 354/354 PDF ve 177/177 HTML statik içerik alanı, 54 yeni PDF link hedefi. 6035 eski PDF sayfa akışı, 7766 ses eki, 6525 bağlantı, 8427 soru ID ve 16253 input/1317 textarea kimlik ve sıra korunmuş. ZIP 7791/7792 aynı, CRC PASS. Yeni girişler otomatik kaydedilmez. Gerçek canlı HTML ve PDF okuyucu etkileşimi, bağımsız dil/fonetik/pedagoji, kalıcılık ve pilot açık. Kanıt kanitlar/KABUL_08.md; matris ALT_MADDE_KABUL_MATRISI.md.
Sıradaki: 14.6 görsel bütünlük, 14.1 çeviri kapsamı ve 14.7 cevapların açılması; diğer 232 açık satır korunur.


## Kabul 09 — güncel durum
Kabul 09 (2026-12-05): V65.8 HTML ve V64.8 A1/A2 korunuyor; V64.9 B1/ALL. 2543 PDF yerleşimi tarandı, sayfa dışı 0; ALL 70 uyarı sayfası temas görselleri incelendi. 1127 HTML img, 104/104 kullanılan kaynak decode, üç portre DOM türünde statik contain/radius 0. Max portresi ALL 635/B1 170 oval kırpma ve oran hatası düzeltildi, dış piksel 0. 22398 eski akış, 4489 link, 5373 dosya eki eşit. 14.6,17.12,17.EK.02 kısmi; 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Tam görsel/gerçek tarayıcı ve orijinal kaynak bütünlüğü açık. 14.1/14.7 bu oturum değiştirilmedi. Kanıt kanitlar/KABUL_09.md.
Sıradaki 14.1 çeviri kapsamı ve 14.7 erken cevap açılması. 14.6 tam görsel kanıt açık.


## Kabul 10 — güncel durum
Kabul 10 (2026-12-05): V65.10 HTML / V64.10 PDF. 1075 Almanca-Türkçe çifti (90 dersin 907 özgün konuşma birimi ve 168 uzun/ek okuma paragrafı) iki PDF edisyonunda aynı veya komşu sayfada eşleşti. A1 362, A2 351, B1 362. 205 çeviri öğesi genel hide-tr sistemine bağlandı; izole screen render 205 görünür/0 gizli. 8036 legacy reveal düğmesi ve 1054 model/dikte details alanı mevcut yanıt şartına bağlandı, 15/15 mock olay testi; gerçek tarayıcı açık. 5 benzersiz PDF model cevabı 10 konumdan ayrı açıklamalı anahtarlara taşındı, 20 yeni link. 6237/6251 eski sayfa akışı birebir, 14 hedefli sayfada dış piksel 0, 6579 eski link, 7766 ek payload, 8427 soru ID, 16277 input ve 1317 textarea korundu; ZIP 7791/7792 eski girdi eşit, CRC PASS, 1 yeni JS. 14.1,14.7,16.4,17.02,17.11 kısmi; 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Gerçek tarayıcı/PDF okuyucu, dil ve tüm cevap kapsamı açık. Kanıt kanitlar/KABUL_10.md.
Sonraki: 05 günlük hayat senaryolarının 90 özgün hedefi, gerçek ders ve iletişim uygulaması. 14.1/14.7/16.4/17.02/17.11 gerçek etkileşim ve tüm kapsam açık, 14.6 görsel bütünlük açık.


## Kabul 11 — güncel durum
Kabul 11 (2026-12-05): V65.11 HTML / V64.11 PDF. 90 özgün 05 iletişim hedefi kart bazlı 720/720 alan ve kesin PDF/HTML konum eşleşmesi. 90 model iki PDF edisyonunda 180 erken cevap konumundan ayrı anahtara taşındı. 7 hedefe somut ikinci durum/model/Türkçe/gerekçe eklendi: 05.05.A2,05.08.B1,05.09.B1,05.16.A1,05.16.B1,05.19.B1,05.23.B1. 46 yeni fiziksel sayfa, 424 yeni link, 6217 değişmeyen eski PDF sayfa akışı, 38 hedefli eski sayfada dış piksel farkı 0, 6599 önceki link, 7766 ek payload korundu. HTML 7792/7793 eski ZIP girdisi eşit, CRC başarılı, soru/ses/görsel/script/giriş sırası aynı. 90 05 satırı ve 14.7/16.4/17.01/17.13 kısmi kanıt. Yeni kapanış 0, 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Yönetilen tarayıcı politikası sürüyor; gerçek HTML/PDF okuyucu tıklama, ses, mikrofon, kayıt ve bağımsız dil/öğrenci testi açık. İki yeni yanıt aynı mevcut textarea'ya yazılır; iki ayrı denemenin zorunlu olduğu doğrulanmadı. Kanıt kanitlar/KABUL_11.md. Kullanıcının yedi adım kuralı değişmedi.
90 iletişim satırı gerçek işlev aşamasında açık; diğer tüm açık kriterler korunuyor. Yetkili gerçek çalışma ortamı yoksa simülasyonu kabul yerine koyma. Kullanıcının yedi adım talimatı dışında karar alma.


## Kabul 12 — güncel durum
Kabul 12 (2026-12-05): V65.12 HTML / V64.12 PDF. 18.01 kaynak-yöntem uyumu kabulü; 7 özgün kaynak gerçek yayın kayıtları/yazar açıklamalarına karşı doğrulandı. A1/A2 kaynakça eksikliği giderildi, dört PDF'ye 2 sayfa ve HTML #k12-research alanına kaynak, yöntem ve uygulama sınırı eklendi. 7 gerçek kitap örneği, 28 PDF kaynak kaydı, 7 HTML kaynak kaydı; 8 yeni fiziksel sayfa render, 9 URL hedefi her ciltte, 6297 eski kapak dışı içerik akışı, 7023 önceki bağlantı, 7766 eski dosya eki, 7792/7793 HTML ZIP kaynağı ve eski giriş/soru/ses/görsel öğeleri korundu. 93/325 (%28,62) -> 94/325 (%28,92), 231 açık (224 doğrulama,7 düzeltme); 18. başlık 1/4. Nation ve Dunlosky doğrudan yayınevi açılışı başarısız, indeksli özgün özet ve yazar açıklaması kullanıldı. Canlı tarayıcı/PDF okuyucu, 90 dersin uygulama kanıtı, bağımsız editör ve pilot açık. Yedi adım kuralı değişmedi. Her oturum sonunda 18 başlık tamamlanan/kalan tablosu ve önceki/güncel kabul oranı verilir. Kanıt kanitlar/KABUL_12.md.
18.02,18.03,18.04 ve 228 diğer satır açık. Canlı platform erişim engeli çözülmeden canlı işlev iddiası yapılmaz.


## Kabul 13 — güncel durum
Kabul 13 (2026-12-05): V65.13 HTML / V64.13 PDF. 03.2 özgün karakter öğretim rolü içeriği kabul edildi. Dört mevcut karakterin gerçek sahnesi doğrulandı, Mehmet üç seviyede Türkçe-Almanca köprü sahnesine eklendi; üç eski özgün Almanca örnek/ses yeniden kullanıldı. 90 ana+90 yan hikâyenin 907 Almanca birimi güncel iki formatta tekrar doğrulandı. 03.5 açık: 90 uzun okuma rotasında 85 farklı hazırlık ID, beş yinelenen eşleme. 6 yeni fiziksel PDF sayfası, 6 MP3 eki, 12 bağlantı hedefi, üç MP3 decode. 6299 eski içerik akışı, 7071 bağlantı, 7766 eski ek, 7792/7793 ZIP girdisi korunmuş; hedef dışı piksel farkı 0. 94/325 (%28,92) → 95/325 (%29,23), 230 açık (223 doğrulama,7 düzeltme); 03. başlık 1/5. 03.1/03.3/03.4/03.5 açık. Gerçek tarayıcı/okuyucu, oynatma, bağımsız dil ve öğrenci testi açık. Kanıt kanitlar/KABUL_13.md.
Sonraki odak 03.5 uzun okuma/yan hikâye ilişkisi, 03.4 kronoloji; gerçek canlı işlev engelleri ve diğer açık maddeler korunur.


## Kabul 14 — güncel durum
Kabul 14 (2026-12-05): 03.1,03.3,03.5 statik anlatı içeriği kabulü, 95/325 (%29,23) → 98/325 (%30,15), 227 açık (220 doğrulama,7 düzeltme). 03 başlık 4/5. 90 ana/yan çift 907 metin birimi, 90 yeni bağlama özel görev, 90 uzun okuma ve 90 farklı hazırlık dersi (85 birincil+5 tamamlayıcı). 65/65 paragraf/sayfa sınırı, 90 iletişim sorusu konumu, 78 yeni sayfa renderı, 916 yeni bağlantı. 6311 önceki sayfa akışı,7083 link,7772 ek,7792/7793 ZIP kaynak baytı eşit; 0 hedef dışı piksel. V65.14/V64.14. 03.4 kronoloji,04.1–04.4 CEFR, canlı tarayıcı/okuyucu, fonetik, bağımsız dil ve öğrenci pilotu açık. Kanıt: kanitlar/KABUL_14.md.
Sonraki odak: 03.4 ve 04.1–04.4. 05.01–30 gerçek iletişim ve dil incelemesi açık.


## Kabul 15 — 2026-12-05, kısmi içerik denetimi
V65.14/V64.14 değişmedi. 03.4 ve 04.1–04.4 hedefleri: birleşik PDF indeksli gerçek market A1→A2→B1 ve anahtar A2→B1 sahneleri, beş temanın üçlü model kartları ve resmi CEFR ölçütü incelendi. Dört somut düzeltme adayı K15-P01–P04 kaydedildi; iki formatta uygulanmadı. Kütüphane'deki beş güncel ham dosya aktarımı yetki nedeniyle reddedildi, SHA256/HTML/render/regresyon doğrulanamadı; eski sürüme dönülmedi. Adım 2 PDF kısmi, son tamamlanan 1. Yeni kapanış 0; 98/325 (%30,15), 227 açık (220 doğrulama,7 düzeltme). Kanıt ve adaylar kanitlar/KABUL_15.md. Sonraki önkoşul yetkili güncel beş dosyanın ham baytları; 03.4 ve 04.1–04.4 kaldığı yerden, tüm 30 grup ve düzeltme adaylarıyla devam.
