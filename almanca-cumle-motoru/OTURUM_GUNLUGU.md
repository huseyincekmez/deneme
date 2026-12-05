# Oturum günlüğü (eklemeli kayıt)
Eski kayıtlar silinmez. Bu başlangıç özeti önceki oturum raporlarına dayanır; tarih/kanıt olmadığı yerde yeni doğrulama iddia edilmez.

| Sürüm | Önceki raporlanan çalışma | Açık sınır |
|---|---|---|
| V47–49 | 90 ders, 18 başlık, V48 tekrar denetimi, 3 cilt | V49 HTML tam kaynak bulunamadı |
| V50–52 | 111 birikimli ek görev | Ana entegrasyon daha sonra V60 |
| V53 | 459 tekrar kaydı kararları, 50 sorunun PDF değişimi | HTML daha sonra aktarıldı |
| V54 | 788 fotoğraf yerleşimi, 279 sayfa, 90 ders taraması | Tüm görsel doğrulama açık |
| V55 | 90 çalışma rotası | Four Strands yanlış yorumlanmıştı, %100 geri çekildi |
| V56 | 7486 MP3; V43 HTML tabanı, 50 soru düzeltmesi | V49 eşdeğerliği, PDF ses ve fonetik açık |
| V57 | Özgün Four Strands, 990 görünüm, 180 PDF ses eki, tekrar/yedek | Gerçek tarayıcı, mikrofon, PDF oynatma |
| V58 | 32 devam sahnesi, 180 dinleme, 270 konuşma, 30 karma tekrar, 90 senaryo | Tek ana hikâye uzunluğu ve seviye |
| V59 | 140 B1 kalıbı, 2740 başlık, 20 gramer istasyonu, 7658 MP3 | Tam dil/fonetik |
| V60 | 111 ek görev, 9 sınav, 5 oyun, 7664 MP3 | 25 tür, gerçek kayıt, alternatif son |
| V61 | Birleşik yedek, fotoğraf CSS, 10410 bağlantı | Tam tarayıcı, görsel ve dil |
| V62 | 22 metin kuralı, 112 HTML/33 PDF değişiklik | 6 kural PDF açık, fonetik |
| V63 | 89 bağlam görevi ve yedek entegrasyonu | 21/25 etiket, gerçek işlevler |
| V64 | 90 konuşma paneli, 180 ses, 30 seviye grubu | Fiziksel mikrofon ve fonetik |
| V65 | HTML 77.5→16.4 MB; 106 tekil görsel; V64 PDF denetimi | Tam tarayıcı/kayıt, görseller, PDF/HTML eşitliği |

## 2026-12-04 — GitHub devir teslim kurulumu
Amaç: sohbet kotası dolduğunda yeni sohbetin mevcut durumdan devam etmesi.
Yapılan: V47 PDF 721–735 tasarım metni okundu, V65 denetim JSON'u okundu. Kurallar, şartname matrisi, mevcut durum, 15 iş, envanter ve oturum şablonu oluşturuldu.
Eğitim dosyalarında yeni değişiklik yapılmadı. Yeni kapanan ana başlık yok. Geçerli taban V65 HTML + V64 PDF. GitHub depo herkese açık; büyük eğitim dosyaları ve kişisel veriler yüklenmedi.

## Her yeni oturum şablonu
- Tarih / oturum kimliği / başlangıç sürümü ve hash:
- Okunan kaynaklar / önceki commit:
- Hedef iş ID'leri ve özgün alt madde ID'leri:
- Gerçekte değiştirilen dosya, satır/sayfa/öğe:
- PDF test: yöntem, sonuç, kanıt:
- HTML test: yöntem, sonuç, kanıt:
- Regresyon testleri, başarı/başarısız/doğrulanamadı:
- Bu oturum kapatılan alt maddeler:
- 18 başlığın pay/payda oranı (bilinmiyorsa bilinmiyor):
- 15 işin kapalı/açık durumu:
- Açık engeller ve bir sonraki somut iş:
- Yeni dosyalar ve hash, saklama konumu:
- GitHub commit SHA (yazdıktan sonra doğrula):

## 2026-12-04 — Alt madde matrisi ve 7 adım kuralı
Kullanıcı talimatı: 18 başlığın açık alt maddeleri tek tek izlenecek; 1 hedef, 2 PDF/HTML karşılığı, 3 hata tespiti, 4 iki format düzeltme, 5 gerçek işlev testi, 6 regresyon, 7 kanıtlı kapanış sırası değişmeyecek. Her oturum ilerlemesi kullanıcıya ve GitHub'a raporlanacak. Şartname ve devir belgeleri GitHub'dan geri okundu. 325 takip satırlı ALT_MADDE_KABUL_MATRISI.md oluşturuldu (317 hedef + 8 çapraz şart; commit 2c242c72354888a375569b9b9f64cc67249fee35). 318 doğrulama açık, 7 düzeltme/inceleme açık, 0 tam zincir kapanış. Bu oturum eğitim dosyasını değiştirmedi ve yeni teknik test yapmadı. V65 HTML/V64 PDF sabit. Önceki kazanımlar korunacak ve geçerli kanıtlar tekrar kullanılacak. Sonraki oturum gerçek kaynak dosyaları üzerinden adım 2 ile başlayacak, sonuç her satırda tutulacak.

## 2026-12-04 — Kabul 01
Başlangıç V65 HTML/V64 PDF, hashler envanterle eşleşti. Hedef satırlar 17.EK.01,14.2,17.EK.03. Adımların sonuçları kanitlar/KABUL_01.md (commit 7909f24013fa1c2531c3c5277a27f6102138bc6d). TR14–19 + PH01 7 hedefli düzeltme, ALL/B1 6+6 sayfa, HTML tek kelime; A1/A2 değişmedi. İlk TR18 metin genişliği ön kontrolü başarısız, boyut küçültülerek yeniden test edildi. 22 eski literal kural 4 PDF ve HTML/JS/JSON kaynaklarında 0; 3505 değişmeyen sayfa metni, hedef dışı 0 piksel, link/yer imi/ek baytı aynı; ZIP 7791/7792 aynı CRC PASS. Chromium tam navigasyon engelli ERR_BLOCKED_BY_ADMINISTRATOR. Yedi adımlı tam kabul tamamlanmadı, 0/325 kapalı, 318 doğrulama açık, 7 düzeltme/inceleme açık. Başlıklar 0/18. Matris 3 satır kanıtla güncellendi (199cd59dec9f23ff91ea7ab327fc6e79da14ab4f). Çıktı V65.1 HTML / V64.1 ALL+B1 / V64 A1,A2. Sonraki oturum gerçek kaynakla devam; yetkili tarayıcı engeli ayrı izlenir. Büyük eğitim dosyaları GitHub'da değil. Envanter güncel.

## 2026-12-04 — Kabul 02
Önceki taban V65.1/V64.1 ALL+B1 ve V64 A1/A2, 5/5 hash eşleşti. 07.19/07.18/02.5/14.3 kapsamında 90 ana ders: 108 dikte, 87 ana dinleme, 86 karma tekrar, 281 soru konumu. İlk eşleştirmede 3 farklı sayfa referansı, 1 E-Mail satır bölünmesi ve 86 karma tekrar ayrı çözüldü. İlk toplu script timeout; ayrı doğrulama ve PDF çalıştırmaları PASS. 281 ek her PDF edisyonunda (562 fiziksel), 192/192 MP3 PCM, 426 render hedef dışı 0 piksel, 4456 değişmeyen metin, önceki PDF link/yer imi/ekler aynı. HTML 281 açıklama düzeltildi; 8036 kimlik/ses düğmesi/script korundu, 7791/7792 byte-identical, CRC PASS. Tam tarayıcı ve okuyucu oynatma açık; yönetici politikası URLBlocklist=* ve mikrofon kapalı, atlatılmadı. 4 satır kısmi; yeni tam kapanış 0, 0/325 ve 0/18. Kanıt commit e48037eb1e3f63ca3e7ca0271fe6b65b4d798cf2, matris c6356a610a89441781e8d5e930b25c24fd0abb0c. V65.2/V64.2 dosya hashleri envanterde; sonraki iş mevcut alt maddelerin ek kapsamı ve pedagojik/dilsel denetim. V58 rota verisi 32/90 ayrı ana okumanın alt sınır altında olduğunu gösteriyor; 12.03 gerçek kaynak denetimi açık. Tam kapanış sayılmadı.

## 2026-12-04 — Kabul 03
5/5 kaynak hash eşleşti. 12.01–03 A1/A2/B1 özgün sayısal kriterleri adım 1–7 uygulandı. 32 kısa okuma gerçek ana hikâye içine entegre (11/10/11); 58 eski seçili metin yeniden doğrulandı. A2 read22/23 ikinci sayfaları eksik, ALL 1185/1238'den geri alındı, A2 336↔679 ve 347↔680. B1 iki sayfa sonu bölünmüş cümle doğrulandı. 90 ana+90 mini, 639+268 özgün metin birimi iki PDF edisyonu; 180/180 WeasyPrint statik render. 64 PDF yeni okuma kopyasında iki dil eşit, 124 yeni okuma sayfası + 2 restore sayfa, 128 MP3 yeni ek, 2004 eski ek bayt eşit, eski 4882 sayfanın orijinal akışları korunmuş; 66 link alanı dışında 0 piksel, 4816 akış değişmedi. HTML 7791/7792 bayt eşit, ID/audio/script/src aynı. İlk hatalı seçici, ZIP nesnesi, B1 layout, PDF akış önek ve sayfa-bound annotation test hataları yeniden testte düzeltildi; detay kanıtta. 9 satır kapalı, 316 açık (309+7), %2,77; 12. başlık 9/28; diğer kapsam açık. Matris commit 52e8da3233eeb27b32ba35f8a9c00a6544ea0667, kanıt e43ea38d52dea72d5e1c947413e168cc58d38cf6. V65.3/V64.3 güncel; gerçek tarayıcı/mikrofon/PDF oynatma testleri açık. Sıradaki somut iş 12.04–12.10 sayısal kapsamı; pedagojik kalite ve tam işlev ayrı. Büyük paketler sohbet tesliminde.


## Kabul 04 — güncel durum
Kabul 04 (2026-12-04): V65.4 HTML / V64.4 PDF. 14 yeni sayısal kabul (12.04 üç seviye, 12.05 A1/A2, 12.06–08 üç seviye); 23/325 kapalı (%7,08), 302 açık (294 doğrulama, 8 düzeltme). 12. başlık 23/28. 2740 ortak ID'li sözlük kartı üç cilt ve ALL, 5480 yeni MP3 eki; A1/A2'ye 60 mevcut rol kartı+ayrı anahtar ve 120 MP3 eki; 360 rol/tekrar bağlantısı düzeltildi. 5920/5920 statik kaynak render, 7789/7792 ZIP kaynakları eşit, CRC PASS, 8036 soru ID korundu. 90 beceri paneli, 180 dinleme, 270 konuşma, 30 tekrar. 9 sınavın veri/PDF eşleşmesi var, gerçek HTML runtime açık. B1 1726/1800 kesin eşleşme; 74 daha doğrulanmalı, gerçek eksik sayısı bilinmiyor. Ana ders ortalama 38,5/38,4/38,4 soru, A2/B1 yaklaşık 50/60 hedefi açık. Tarayıcı politikası, mikrofon, PDF okuyucu oynatma, dil ve fonetik ayrı açık. Kanıt: kanitlar/KABUL_04.md; matris: ALT_MADDE_KABUL_MATRISI.md.
Önceki 9 kapalı satır regresyonda korunmuş; kapsam taraması timeout, link from_ ve boş paragraf seçici hataları parçalı testte giderildi. Kanıt commit 88440da5f1cb11b206c6f872872eea88a38598f8, matris commit e794263f94eb01186ccb5ccac903a1cb60a3c34e.


## Kabul 05 — güncel durum
Kabul 05 (2026-12-04): V65.5 HTML / V64.5 PDF. 12.05.B1 ve 12.10 sayısal/statik kabul kapalı. 25/325 (%7,69), 300 açık (293 doğrulama,7 düzeltme); 12. başlık 25/28. Eski soru eşleşmeleri A1 2475/2275 farklı, A2 2292/2147, B1 2398/2247; B1 2247/2247 statik render. 675 mevcut görev derslere bağlandı, 391 yeni yazılı soru/model cevap/gerekçe; 90 rota A1 1227, A2 1500, B1 1800. 90/90 ders hedefi. HTML 8427 soru ID, 7791/7792 kaynak eşit, CRC ve Node sözdizimi PASS, 481/481 statik render. PDF 342 yeni fiziksel sayfa, 782 soru/782 model cevap konum doğrulaması, 2008 yeni link hedefi yapısal doğrulama, 7732 eski ses eki payload ve 3075 eski link korundu, hedef dışı piksel farkı 0. Önceki 23 kabulün kaynakları korundu; tam etkileşim regresyonu yapılmadı. 12.09 A1/A2/B1 gerçek sınav çalışma zamanı açık. Yönetilen tarayıcı politikası atlatılmadı; PDF okuyucu etkileşimi, ses, mikrofon, bağımsız dil/fonetik/pedagoji açık. Kanıt: kanitlar/KABUL_05.md; matris: ALT_MADDE_KABUL_MATRISI.md.
İlk ID biçimi eşlemesi genişletildi; PDF batch timeout ayrı ALL çalışmasıyla giderildi, q/Q sarmalama nedeniyle prefix testi sıralı alt dizi/piksel kontrolüyle düzeltildi; bir yeni tekrarlı prompt değiştirildi. Kanıt commit 98a6f8b4141901c54b4f4e54bdc8ab22dfc54585, matris 0c6e1e9d2c6694b20c56f6427259f2ef8f823eba.

## Kabul 06 — devir bağlantısı
Kabul 06 ayrıntılı kanıtı: kanitlar/KABUL_06.md. Bu oturumda 60 statik gramer içeriği kabul edilmişti ve 85/325 seviyesine ulaşılmıştı. Eski kayıtlar korunmuştur.

## Kabul 07 — 2026-12-04
90 özgün gramer sorusu, 180 eski hedef ve 90 yeni bağlam uygulaması. İki formatta 90 ders doğrulandı; 900 HTML ve 1800 PDF içerik alanı, 88 yeni sayfa, 994 yeni bağlantı. Önceki 6141 kapak dışı akış, 7766 ses eki, 5531 bağlantı ve 8427 soru kimliği korundu. İlk toplu iş ve regex zaman aşımı sonrası ayrı seviye testleri başarılı; hedef-cümle uyumu için bazı kartlar yeniden düzenlendi ve yeniden test edildi. 13.SARMAL statik içerik kabulü, 86/325 kapalı, 239 açık. 08.4 ve 17.05 kısmi. Gerçek platform etkileşimi, öğrenci tekrarı, kalıcılık ve bağımsız dil denetimi açık. V65.7/V64.7 adayları ve hashler DOSYA_ENVANTERI.md dosyasında. Kanıt: kanitlar/KABUL_07.md, commit 01ab9e4d7174ce62c7718c3921e2c5503a95c5d9; matris 07ef5eb880d22af055f2b5df54d657bb7d642a0c. Sonraki iş 09 ve 14.4/14.5 içerik ve renk denetimi.


## Kabul 08 — güncel durum
Kabul 08 (2026-12-04): V65.8 HTML / V64.8 PDF. 09.1–09.5 ve 14.4–14.5 statik öğretim/tasarım kabulü, 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). 09. başlık 5/5; 14. başlık 2/9; 12. başlık 25/28, 13. başlık 61/64. 1/18 ana başlık kapalı. 11 bağlam örneği, 24 açıklamalı görev, ayrı hâl/artikel renk paleti, die Kosten çoğul kartı nötr. 190 eski PDF renk sayfası, 792 metin parçası, 198 değişen sayfanın renderında hedef dışı fark 0; 18 yeni fiziksel sayfa, 354/354 PDF ve 177/177 HTML statik içerik alanı, 54 yeni PDF link hedefi. 6035 eski PDF sayfa akışı, 7766 ses eki, 6525 bağlantı, 8427 soru ID ve 16253 input/1317 textarea kimlik ve sıra korunmuş. ZIP 7791/7792 aynı, CRC PASS. Yeni girişler otomatik kaydedilmez. Gerçek canlı HTML ve PDF okuyucu etkileşimi, bağımsız dil/fonetik/pedagoji, kalıcılık ve pilot açık. Kanıt kanitlar/KABUL_08.md; matris ALT_MADDE_KABUL_MATRISI.md.
İlk HTML modül adı çakışması düzeltildi. Çoğul kartı kenarı yeniden renklendirildi. Birleşik PDF son toplu test zaman aşımı, üç yapısal aralık ve ayrı render testinde tekrar PASS. Eski metin girişlerinin sırası korunmak için yeni alanlar text input olarak değiştirildi. Kanıt commit eaf27f9c68c561a03db9e0b93972376f50f697bc, matris e81533b4d8774bf60f1983c7e02bbae23af54224.


## Kabul 09 — güncel durum
Kabul 09 (2026-12-05): V65.8 HTML ve V64.8 A1/A2 korunuyor; V64.9 B1/ALL. 2543 PDF yerleşimi tarandı, sayfa dışı 0; ALL 70 uyarı sayfası temas görselleri incelendi. 1127 HTML img, 104/104 kullanılan kaynak decode, üç portre DOM türünde statik contain/radius 0. Max portresi ALL 635/B1 170 oval kırpma ve oran hatası düzeltildi, dış piksel 0. 22398 eski akış, 4489 link, 5373 dosya eki eşit. 14.6,17.12,17.EK.02 kısmi; 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Tam görsel/gerçek tarayıcı ve orijinal kaynak bütünlüğü açık. 14.1/14.7 bu oturum değiştirilmedi. Kanıt kanitlar/KABUL_09.md.
İlk xref regresyon scriptinde değişken hatası giderildi, kaynak yeniden kopyalanarak PASS alındı. Kanıt ddc023409646da63bdaac0cad96b7ca361c36991, matris 5074321baff8dba80e4e3c728b14f6b015690eed.


## Kabul 10 — güncel durum
Kabul 10 (2026-12-05): V65.10 HTML / V64.10 PDF. 1075 Almanca-Türkçe çifti (90 dersin 907 özgün konuşma birimi ve 168 uzun/ek okuma paragrafı) iki PDF edisyonunda aynı veya komşu sayfada eşleşti. A1 362, A2 351, B1 362. 205 çeviri öğesi genel hide-tr sistemine bağlandı; izole screen render 205 görünür/0 gizli. 8036 legacy reveal düğmesi ve 1054 model/dikte details alanı mevcut yanıt şartına bağlandı, 15/15 mock olay testi; gerçek tarayıcı açık. 5 benzersiz PDF model cevabı 10 konumdan ayrı açıklamalı anahtarlara taşındı, 20 yeni link. 6237/6251 eski sayfa akışı birebir, 14 hedefli sayfada dış piksel 0, 6579 eski link, 7766 ek payload, 8427 soru ID, 16277 input ve 1317 textarea korundu; ZIP 7791/7792 eski girdi eşit, CRC PASS, 1 yeni JS. 14.1,14.7,16.4,17.02,17.11 kısmi; 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Gerçek tarayıcı/PDF okuyucu, dil ve tüm cevap kapsamı açık. Kanıt kanitlar/KABUL_10.md.
İlk çift taraması iki öğeli konuşma satırlarının yalnız ilkini alıyordu, her de öğesine genişletildi. Üç sayfa sınırı düzeltildi. İlk A2 cevap anahtarındaki başlık karışması, kaynak sorusu önceki sayfadan doğrulanarak A2/ALL yeniden üretildi. Kanıt 3bf8e0f1fddeffbcffd913d634be789331568a81, matris edfb34c89e06ddad159ef3c9ef20bae6e27c5e64.


## Kabul 11 — güncel durum
Kabul 11 (2026-12-05): V65.11 HTML / V64.11 PDF. 90 özgün 05 iletişim hedefi kart bazlı 720/720 alan ve kesin PDF/HTML konum eşleşmesi. 90 model iki PDF edisyonunda 180 erken cevap konumundan ayrı anahtara taşındı. 7 hedefe somut ikinci durum/model/Türkçe/gerekçe eklendi: 05.05.A2,05.08.B1,05.09.B1,05.16.A1,05.16.B1,05.19.B1,05.23.B1. 46 yeni fiziksel sayfa, 424 yeni link, 6217 değişmeyen eski PDF sayfa akışı, 38 hedefli eski sayfada dış piksel farkı 0, 6599 önceki link, 7766 ek payload korundu. HTML 7792/7793 eski ZIP girdisi eşit, CRC başarılı, soru/ses/görsel/script/giriş sırası aynı. 90 05 satırı ve 14.7/16.4/17.01/17.13 kısmi kanıt. Yeni kapanış 0, 93/325 (%28,62), 232 açık (225 doğrulama,7 düzeltme). Yönetilen tarayıcı politikası sürüyor; gerçek HTML/PDF okuyucu tıklama, ses, mikrofon, kayıt ve bağımsız dil/öğrenci testi açık. İki yeni yanıt aynı mevcut textarea'ya yazılır; iki ayrı denemenin zorunlu olduğu doğrulanmadı. Kanıt kanitlar/KABUL_11.md. Kullanıcının yedi adım kuralı değişmedi.
İlk genel metin eşlemesi tekrar eden iki soruyu farklı sayfada da buldu; son kart sınırı/ID ve özgün sıra denetiminde 720/720. İlk yeni PDF kartında görünür model/geri dönüş linki ve kapak sayfa bilgileri eksikti; orijinalden yeniden üretildi. Aktarma rotası kurgusal olarak etiketlendi. Kanıt commit 45aa422415d3fed7ae825b299a11bc6ed243bf5f, matris bfa0f31221ae43e9543fce4cac1b82ef4e4ce5ca.


## Kabul 12 — güncel durum
Kabul 12 (2026-12-05): V65.12 HTML / V64.12 PDF. 18.01 kaynak-yöntem uyumu kabulü; 7 özgün kaynak gerçek yayın kayıtları/yazar açıklamalarına karşı doğrulandı. A1/A2 kaynakça eksikliği giderildi, dört PDF'ye 2 sayfa ve HTML #k12-research alanına kaynak, yöntem ve uygulama sınırı eklendi. 7 gerçek kitap örneği, 28 PDF kaynak kaydı, 7 HTML kaynak kaydı; 8 yeni fiziksel sayfa render, 9 URL hedefi her ciltte, 6297 eski kapak dışı içerik akışı, 7023 önceki bağlantı, 7766 eski dosya eki, 7792/7793 HTML ZIP kaynağı ve eski giriş/soru/ses/görsel öğeleri korundu. 93/325 (%28,62) -> 94/325 (%28,92), 231 açık (224 doğrulama,7 düzeltme); 18. başlık 1/4. Nation ve Dunlosky doğrudan yayınevi açılışı başarısız, indeksli özgün özet ve yazar açıklaması kullanıldı. Canlı tarayıcı/PDF okuyucu, 90 dersin uygulama kanıtı, bağımsız editör ve pilot açık. Yedi adım kuralı değişmedi. Her oturum sonunda 18 başlık tamamlanan/kalan tablosu ve önceki/güncel kabul oranı verilir. Kanıt kanitlar/KABUL_12.md.
İlk geniş tekrar taraması zaman aşımı; kesin sayfa konumuyla yeniden PASS. İki yayınevi doğrudan açma engeli, indeksli özet ve yazar açıklamasıyla bilimsel yöntem uyumu kontrolü. Kanıt abde7dbde85bc3c44924bf46a25523a939f919d1; matris d33390630a23c1587f800390350227e66c639af8.


## Kabul 14 — güncel durum
Kabul 14 (2026-12-05): 03.1,03.3,03.5 statik anlatı içeriği kabulü, 95/325 (%29,23) → 98/325 (%30,15), 227 açık (220 doğrulama,7 düzeltme). 03 başlık 4/5. 90 ana/yan çift 907 metin birimi, 90 yeni bağlama özel görev, 90 uzun okuma ve 90 farklı hazırlık dersi (85 birincil+5 tamamlayıcı). 65/65 paragraf/sayfa sınırı, 90 iletişim sorusu konumu, 78 yeni sayfa renderı, 916 yeni bağlantı. 6311 önceki sayfa akışı,7083 link,7772 ek,7792/7793 ZIP kaynak baytı eşit; 0 hedef dışı piksel. V65.14/V64.14. 03.4 kronoloji,04.1–04.4 CEFR, canlı tarayıcı/okuyucu, fonetik, bağımsız dil ve öğrenci pilotu açık. Kanıt: kanitlar/KABUL_14.md.
İki toplu işlem süre sınırı sonrası ara JSON ve ZIP doğrulanarak devam edildi; 65 kesintili metin eşleşmesi gerçek Almanca paragraflar ve sayfa sınırları üzerinden giderildi. Kabul 13 kayıtları kanitlar/KABUL_13.md; Kabul 14 kanıt commit 306e557cf06a8005284b627862d91e5d15047cfb; matris f01072921c7f19f9fa9aba06f2d9ca70516ad6a0.


## Kabul 15 — 2026-12-05, kısmi içerik denetimi
V65.14/V64.14 değişmedi. 03.4 ve 04.1–04.4 hedefleri: birleşik PDF indeksli gerçek market A1→A2→B1 ve anahtar A2→B1 sahneleri, beş temanın üçlü model kartları ve resmi CEFR ölçütü incelendi. Dört somut düzeltme adayı K15-P01–P04 kaydedildi; iki formatta uygulanmadı. Kütüphane'deki beş güncel ham dosya aktarımı yetki nedeniyle reddedildi, SHA256/HTML/render/regresyon doğrulanamadı; eski sürüme dönülmedi. Adım 2 PDF kısmi, son tamamlanan 1. Yeni kapanış 0; 98/325 (%30,15), 227 açık (220 doğrulama,7 düzeltme). Kanıt ve adaylar kanitlar/KABUL_15.md. Sonraki önkoşul yetkili güncel beş dosyanın ham baytları; 03.4 ve 04.1–04.4 kaldığı yerden, tüm 30 grup ve düzeltme adaylarıyla devam.


### Kabul 15 — erişim yeniden doğrulaması (2026-12-05)
Kullanıcının isteğiyle GitHub master 802295d1937b74a50c7f57e214779520e131bee6 tam recursive ağaç incelendi (truncated=false, 26 ağaç girdisi, 24 dosya, 2 dizin). 8 kontrol belgesi ve 15 kabul kanıtı mevcut; PDF/HTML/ZIP yok. Yetkili hesapta listelenen depo deneme, tek dal master; releases boş, Actions artifact sayısı 0; tags endpoint bu bağlantıda reddedildi. Kütüphane A2/B1 V64.14 dosya metadata erişimi başarılı, ham aktarım yeniden aynı yetki hatasıyla reddedildi. Yerel çalışma dizini boş. GitHub erişimi çalışır; eğitim paketinin ham bayt erişimi farklı bir önkoşuldur. Yeni eğitim sürümü, yeni kabul veya hash doğrulaması yok; 98/325 (%30,15), 227 açık. Önceki K15-P01–P04 ve 03.4/04.1–04.4 açık kalır.


## Kabul 15B — 2026-12-05 | PDF ham kaynak geri kazanımı ve gerçek düzeltme
Kullanıcı dört V64.14 PDF ve Kabul14 JSON yükledi; 5/5 SHA256 envanterle eşleşti. V64.15 PDF-only adayları üretildi; V65.14 HTML ZIP yüklenmedi ve değişmedi. K15-P04 bitişik başlık 16 fiziksel konumda düzeltildi (A1 538,540,588,637,652,832,877,901; ALL 1869,1881,2069,2203,2218,2859,3062,3142). Eski V43 kapasite tablolarında V58 arşiv ve güncel 30/30 link açıklaması zaten bulundu; tekrar eklenmedi. P01 A2 9/ALL 248 bağlantılı ayrı örnek 1 L=2 €, 0,5 L=1,50 €, açıklamalı görev/cevap; orijinal hikâye ve MP3 korunur. P02/P03 B1 1046/1047/582/1365 ve ALL 2417/2418/1986/3117 yeni ayrı yoğurt görevi, model, alternatif son ve MHD doğal ifade notuna bağlandı; eski süt dinlemesi değiştirilmedi. A2 yeni s.901–902, B1 s.1401–1402, ALL s.3181–3184. 26 eski hedefli sayfa render, 8 yeni fiziksel sayfa render, 6367 eski sayfa akışı birebir, 7999 eski bağlantı hedefi ve geometrisi, 7772 ek dosya payload, 22 yeni bağlantı hedefi doğrulandı; hedef dışı piksel farkı 0. İlk redaksiyon eski linki kaldırdı, sayfa reload ve link yeniden ekleme ile test PASS (xref aynı olması şart değil, semantik hedef/geometri aynı). Yeni sayfa hedefi önceden oluşturuldu. 90 ana/yan çiftte iki edisyonda 4760/4760 normalleştirilmiş cümle eşleşmesi; 29 ortak çekirdek tema (START yalnız A1, JOB A2/B1); bu, 30 özgün iletişim hedefi haritasının yerine geçmez. A1 anahtar kapı yanında bulunur, A2 başka kayıp olayında cekette bulunur, B1 A2 olayını sürdürür; olaylar zorla tek zincir yapılmaz. Tam kronoloji/CEFR, HTML eşleme, yeni ses, gerçek PDF okuyucu ve bağımsız editör/pilot açık. Kapaklar V64.14 olarak korundu; yeni ekler V64.15 etiketli. Yeni kapanış 0, 98/325 (%30,15), 227 açık (220 doğrulama,7 düzeltme). Geçerli ortak taban V65.14/V64.14; PDF-only adaylar sonraki HTML senkronizasyonu için saklanır. K15-P01–P03 yeni örnek ve dil notu, eski sesli metnin yeniden üretimi değildir. Kanıt: kanitlar/KABUL_15.md; yerel teslim Kabul15_PDF_Denetim.json.
