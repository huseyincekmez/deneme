# Kabul oturumu 01 – 2026-12-04
Başlangıç: V65 HTML / V64 PDF. Kaynak hashleri envanterle birebir eşleşti. Şartname ve yedi adım kuralı okundu. Hedef: 17.EK.01 ve 14.2 (bilinen V62 kalıntıları), 17.EK.03 tam platform teşhis. Diğer dil hedefleri ve 08.11/17.EK.05 açık.
## 7 adım
1. 17.EK.01, 14.2, 17.EK.03 hedefleri belirlendi.
2. V64 ALL sayfa 743,746,753,756,760,761; B1 sayfa 632,635,642,645,649,650; V65 ZIP ana HTML. Tam platform: V65 ana HTML; PDF 2444 sayfa, bağlantılar var; tam işlev eşlemesi açık.
3. Gerçek PDF metni: TR14–TR19 altı eski ifade + PH01 tsug. HTML altı Türkçe kural zaten düzeltilmiş; ersats-tsug. kalıntısı. Chromium 144.0.7559.96 başlatıldı; gerçek tam HTML file:// navigasyonu net::ERR_BLOCKED_BY_ADMINISTRATOR; yönetici politikası atlatılmadı. Kayıt/mikrofon/gezinti testine ulaşılamadı.
4. PDF ALL/B1 7 kalıntı hedefli redaksiyon ve fontla yeniden yazım; HTML tek ersats-tsug. -> ersats-tsuuk. değişimi. A1/A2 değişiklik gerekmiyor; tarandı. İlk TR18 yerleşim ön kontrolü başarısız (136.14 pt, alan 134.48 pt); hiçbir değişiklik yapılmadan yazı boyutu sığacak şekilde azaltıldı, yeniden çalıştırıldı. Orijinaller korunuyor.
5. Gerçek PDF renderer ile 6+6 sayfa öncesi/sonrası; görsel karşılaştırma incelendi. 22 eski literal kural 4 PDF ve HTML/JS/JSON kaynaklarında tarandı: 0 eşleşme. HTML gerçek tarayıcı kullanımı engelli; statik metin testi işlev testinin yerine geçmez.
6. ALL 2444 sayfa (2438 değişmeyen metin); B1 1073 (1067 değişmeyen metin); her iki PDF'de sayfa linkleri, yer imleri ve dosya eklerinin baytları aynı; değiştirilmiş 12 sayfada hedef alan dışında 0 farklı piksel. ZIP 7792 giriş, 7791 byte-identical, tek değişen ana HTML, CRC PASS. HTML çalışma zamanı regresyonu açık.
7. Yedi hedefli metin düzeltmesi gerçekleşti; 17.EK.01 ve 14.2 bütünü kapanmadı (tüm dil ve fonetik denetimi, tam HTML işlevi yok). 17.EK.03 yönetici engeli nedeniyle açık. 0/325 tam kabul; 7 bilinen düzeltme/inceleme açık satır sayısı değişmedi. Hedefli düzeltmeler 7/7; tam kabul değildir.
## Kural ve sayfa kanıtları
| Kural | ALL | B1 | Eski | Yeni | HTML önce/sonra |
|---|---:|---:|---|---|---|
| TR14 | 753 | 642 | tahmin / tahmin, varsayım / varsayım | tahmin / varsayım | Zaten düzeltilmiş |
| TR15 | 756 | 645 | hesaplı / hesaplı, uygun / uygun fiyatlı | hesaplı / uygun fiyatlı | Zaten düzeltilmiş |
| TR16 | 760 | 649 | bağlayıcı / kesin / kesin / bağlayıcı / kesin, bağlayıcı | bağlayıcı / kesin | Zaten düzeltilmiş |
| TR17 | 761 | 650 | kararlaştırmak / kararlaştırmak / randevulaşmak | kararlaştırmak / randevulaşmak | Zaten düzeltilmiş |
| TR18 | 761 | 650 | ertelemek / ertelemek / yerini değiştirmek | ertelemek / yerini değiştirmek | Zaten düzeltilmiş |
| TR19 | 743 | 632 | açıklama, uyarı / bilgi / uyarı / bilgilendirme / ipucu / uyarı / bilgi | açıklama / uyarı / bilgi / ipucu | Zaten düzeltilmiş |
| PH01 | 746 | 635 | tsug | tsuuk | ersats-tsug. -> ersats-tsuuk. |
## Güncel teslim dosyaları
| Dosya | SHA256 |
|---|---|
| Almanca_V65_1_Sesli_HTML.zip | eaa910a73b3210c0456ace651535fc1c2d352dd945996251d6f4e66043a2de27 |
| Almanca_Cumle_Motoru_V64_1_Ana_Kitap.pdf | 5fa1b78001ca9c023de8f5fe915fb613616fc50acf0e7451f471c9d598db681e |
| Almanca_V64_1_B1.pdf | 4efeb4d02994a547a45f739fe0fc0884bf2e9ca632b09efb2a63ffed0da7ba04 |
| Almanca_V64_A1.pdf | 81a1a724ded235067eefc5b4c73cb1dd611c6ff05de844a07273365dfc1663af |
| Almanca_V64_A2.pdf | 149f85ae44a784e3d43c790d5fd9856a4e9f0c3bcc2e2c6378eb16c428412d20 |
| Almanca_Kabul01_Denetim.json | a9c4f81d1fe1e47e2cc339d922aec8e898deba1767247b12c1e9b69fef3d07d3 |
| Almanca_Kabul01_Duzeltme_Kaniti.png | çalışma oturumunda oluşturulan görsel; hash kaydedilmedi |
Dosyalar sohbet tesliminde; büyük baytlar GitHub'a aktarılmadı. ZIP içindeki ana dosya adı uyumluluk için Almanca_Cumle_Motoru_V65.html olarak korundu. Güncel düzeltilmiş aday: V65.1 HTML / V64.1 ALL ve B1; A1/A2 V64. Tam kabul adayı değildir.
## Sonraki somut iş
Tam tarayıcı engeli çözülmeden gerçek platform testini başarılı sayma. Yetkili ortam yoksa dil/içerik ve PDF denetimini sürdürebilir, HTML kaynak testi ile gerçek çalışma zamanı testini ayrı kaydedebilirsin. 17.EK.01 için geniş dil denetimi ve 14.2 için tüm okunuşlar açık. Önceki başarılı testleri yeniden üretmeden hedeflere eşle.
