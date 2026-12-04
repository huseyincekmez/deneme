# Kabul 05 | 2026-12-04
Taban: V65.4 HTML / V64.4 PDF. Beş kaynak SHA256 envanterle eşleşti. GitHub kilitli kuralları, şartname ve Kabul 04 okundu. Önceki 23 kabul korundu. Hedef: 12.05.B1, 12.10; 12.09 A1/A2/B1 gerçek çalışma zamanı testi açık kalır.

## Yedi adım
1. Özgün şart: B1 en az 1800 alıştırma; üç ayrı cilt, benzersiz hedef kimlikleri ve ders başına yaklaşık 40/50/60 soru.
2. Gerçek HTML exercise ID + prompt, üç PDF ve ALL'da numara/ID + soru metni, ders TOC/sayfa aralıkları. 3461/3461 özgün ana ders soru numarası iki PDF edisyonunda bulundu. 
3. İlk eşleme PDF'deki noktalı veya başlıksız soru ID yazımlarını kaçırıyordu. Yeni eşleme 2045 ek kayıt (B1 672) buldu. A1 2475 eşleşme/2275 farklı normalize prompt; A2 2292/2147; B1 2398/2247. B1 kapasite için ek soru gerekmiyordu. Ders başına dağılım ise eksikti.
4. 675 mevcut benzersiz atama ID'li sarmal görev ilgili derse bağlandı (A1 66, A2 248, B1 361); 391 yeni yazılı soru/model cevap/gerekçe (A1 6,A2 99,B1 286) oluşturuldu. Görev türleri: 129 çeviri,77 boşluk,66 soru,56 dönüştürme,34 düzeltme,28 diyalog,1 olumsuzluk. Eski 8036 kayıt korunarak HTML 8427 kayıt, 90 ders rotası ve 130 yeni hedef anchor; yeni sorular mevcut motorla çalışacak biçimde yerleştirildi, modelden farklı açık cevap nötr tutuldu. PDF 90 ders rotası, görünür ders altı geçişi, mevcut görevlere sayfa bağlantısı, yeni sorular ve ayrı cevap sayfaları. Kapak sürüm/sayfa bilgisi güncellendi. 675 eski görev yeni soru değildir. Ders rotası: A1 1155+66+6=1227 (30 ders 40–48); A2 1153+248+99=1500 (30×50); B1 1153+361+286=1800 (30×60).
5. B1 2247 farklı gerçek HTML prompt WeasyPrint ile 48 sayfa render ve 2247/2247 metin eşitliği; 90 rota ve 391 yeni gerçek prompt statik render 481/481, 12 sayfa. 342 yeni fiziksel PDF sayfası render; 782 yeni soru ve 782 model cevap fiziksel konum/metin doğrulaması (cilt+ALL). 675 HTML soru ve kaynak bölüm hedefi yapısal çözümleme, 2008 yeni PDF iç hedef yapısal doğrulama. Canlı tarayıcı, cevap/puan/kayıt, PDF okuyucu tıklama/oynatma ve fiziksel mikrofon testi değildir. Yeni yazılı görevler için bağımsız anadili editörü ve pedagojik atama kalite denetimi açık.
6. ZIP 7791/7792 kaynak baytı aynı, yalnız ana HTML değişti; CRC ve Node sözdizimi PASS, eski 8036 soru ID ve ses/görsel kaynakları korundu. Dört PDF: 5739 eski sayfanın 5555'i tam değişmedi, 5735 eski içerik akışı korundu (4 kapak hedefli düzenleme); 180 ders altı düzenleme, 4 kapakta hedef dışı piksel farkı 0. 7732 eski ses eki payload ve 3075 eski link korundu. İlk eşlemede ID biçimi eksikti; genişletilip tekrar sınandı. Bir tam PDF batch zaman sınırına ulaştı; ALL ayrı çalıştırıldı. PyMuPDF q/Q sarmalama nedeniyle ilk prefix kontrolü başarısız; eski akışların sıralı alt dizi olduğu ve dış piksel eşitliği doğrulandı. Bir yeni prompt eski banka ile aynı bulundu ve değiştirilerek tekrar benzersizlik sınandı. Eski 23 kabulün kaynakları korunur, tam etkileşim regresyonu yapılmadı.
7. 12.05.B1 ve 12.10 sayısal/statik kabul KAPALI. 25/325 (%7,69), 300 açık (293 doğrulama,7 düzeltme); 12. başlık 25/28. Üç sınav maddesi (12.09.A1/A2/B1) gerçek çalışma zamanı açık; önceki 9 sınav verisi korunmuştur. Yönetilen tarayıcı URLBlocklist=* ve AudioCaptureAllowed=false politikasını atlatma. PDF okuyucu etkileşimi, tam dil/fonetik/pedagoji, diğer 17 başlık açık. 18 ana başlığın hiçbiri tüm alt maddeleriyle kapanmadı.

## Dosya kanıtı
| Dosya | Sayfa | SHA256 |
|---|---:|---|
| Almanca_V65_5_Sesli_HTML.zip | — | 5c09520ce576b3351eeeef4b113a12c2a932c49a902286aa9f87c946452c586b |
| Almanca_V64_5_A1.pdf | 864 | 3e410443c1a6b7434ed7c8c85b950d69101700c854bef56f5362f890db6094af |
| Almanca_V64_5_A2.pdf | 854 | 40d608ce7e2cf1348562caad317f0a62bc8d35724e0f9dad03e2d6c1969e1861 |
| Almanca_V64_5_B1.pdf | 1334 | d6de08cee16283b19e9f6df353c3c5ba5830a48f4e584873d17bf003d5b7f2c5 |
| Almanca_Cumle_Motoru_V64_5_Ana_Kitap.pdf | 3029 | 0742c6f857283425291c0464ea2008eb2a801279ded648da2cb352ef812d460b |
| Almanca_Kabul05_Denetim.json | — | ba55fee2472e9d5f61df6a26f2d5d3f3d9fbcde823929162b2627a9963567b17 |
| static_B1_questions.pdf | 48 | 996fe2ac6e2880f6c2b27ca229a4857fbb78bdafbd01591c63db623dc97c220e |
| static_new_tasks.pdf | 12 | a5d5041ebd8219462a1b7992bcb0b60513f6dd14dd4b9d0b53bdc117b8bb5ace |
Ayrıntılı JSON'da 90 rota, 391 soru/cevap, 2045 yeni eşleşme, sayfa haritaları ve dosya hashleri bulunur. Büyük dosyalar sohbet tesliminde, GitHub yalnız metinsel kanıt. Sonraki: gerçek sınav testi yetkili ortamda mümkünse 12.09; mümkün değilse açık tut ve diğer başlıkların gerçek içerik denetimine ilerle.