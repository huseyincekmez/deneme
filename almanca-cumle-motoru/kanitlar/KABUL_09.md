# Kabul 09 | 2026-12-05
Taban V65.8 HTML / V64.8 PDF. Beş kaynak SHA256 envanterle eşleşti. Önceki Kabul 09 başlangıç mesajında düzeltme yapılmamıştı; bu oturum gerçek dosya işlemini tamamladı.
## Yedi adım
1. 14.6 görsel bütünlük; ilgili 17.12 ve 17.EK.02. Özgün şartlar değiştirilmedi.
2. Dört PDF tüm sayfalarında görsel yerleşimi tarandı: A1 494, A2 352, B1 424, ALL 1273; toplam 2543 fiziksel yerleşim (cilt ve ALL kopyaları dahil). HTML gerçek 1127 img öğesi, 104 farklı kullanılan yerel kaynak; 106 dosya gorseller/ dizininde, 2 tanesi img src olarak kullanılmıyor. 104/104 PIL decode. 3 kaynak temas sayfası gözle incelendi.
3. ALL 194 ham yerleşim uyarısı: 186 görsel bbox kesişimi, 43 en-boy oranı uyarısı, 11 metin kesişimi (kategoriler örtüşür). Dört PDF toplam 388 ham uyarı, hiçbirinde sayfa dışı bbox yok. ALL 70 uyarı sayfası render ve temas sayfası gözle incelemesi. Uyarılar otomatik olarak gerçek ihlal sayılmaz: eski üstü kapatılmış görsel katmanları, metinli belge alıştırmaları ve yazı alanı rasterleri de var. Altı belge örneğindeki metin belgeye aittir. Somut hata ALL s.635 / B1 s.170 Max portresi: oval clip ve 0.956 normalize en-boy oranı. HTML aynı 306x412 kaynak 114 kullanım, 3 DOM sınıfı; mevcut global contain, radius 0.
4. İki PDF kopyasında yalnız ilgili çizim akışında oval clip kaldırıldı ve fotoğraf özgün oranıyla mevcut kutuya ortalandı. A1/A2 kaynakları değiştirilmedi. HTML aynı kaynak için zaten contain ve 0 radius içerdiği için değişiklik gerekmiyor; gerçek statik test adım 5. Yeni sürüm yalnız B1 ve ALL, V64.9; A1/A2 V64.8, HTML V65.8. 
5. Düzeltilen iki gerçek PDF sayfasında 3x render farkı; fotoğraf alanı dışı 0 piksel, içi 2962 farklı piksel her kopyada. Son oran 0.99999946. 6x portre öncesi/sonrası görseli incelendi. HTML 3 gerçek DOM sınıfından örnek WeasyPrint statik screen render: object-fit contain ve radius 0 üçünde de doğrulandı. 104/104 kaynak okunuyor. HTML tüm ZIP CRC PASS. Gerçek tarayıcı/mobil/klavye ve tüm görsellerin yerleşim bazlı tam görsel/fonetik dışı kalite testi açık; orijinal kırpılmamış fotoğraf kaynağı doğrulanmadı.
6. ALL ve B1 toplam 22398 değiştirilmemiş içerik akışı byte eşit; iki hedef akış haricinde değişiklik yok. 4489 önceki PDF bağlantısı ve 5373 dosya eki payload eşit, yer imleri ve sayfa adetleri eşit. Düzeltilen sayfa metni aynı, dış piksel 0. A1/A2/HTML byte olarak eski sürüm. İlk regresyon scripti değiştirilen xref değişkeni yanlışlıkla döngüde yeniden kullanıldığı için assertion hatası verdi; doğru changed_x değişkeni ile kaynak yeniden kopyalanıp test başarıyla tamamlandı.
7. Bir benzersiz portre hatası iki PDF kopyasında giderildi. 14.6,17.12,17.EK.02 açık; tüm görsellerin son kullanıcı tarayıcısındaki gerçek yerleşimi ve her fotoğrafın tam görünürlüğü kanıtlanmadı. 14.1 çeviri ve 14.7 cevap açılması bu oturumda değiştirilmedi. 93/325 (%28,62) kapalı; 232 açık (225 doğrulama,7 düzeltme); 1/18 ana başlık. Eski kabul sayıları değiştirilmedi.
## Güncel çalışma dosyaları
| Dosya | SHA256 |
|---|---|
| Almanca_V65_8_Sesli_HTML.zip | f53a79309a9360ef957f37ec2c7f0fb19ee9c9de2a61c062102dd6d91b530c95 |
| Almanca_V64_8_A1.pdf | 28028f706d715120cc3142569a5a556124c81f76a6f1080e72859e2f240e85c4 |
| Almanca_V64_8_A2.pdf | 8a31cb213112de98d86942f1e80dcb0a1bf533d8cfaabf9f535e7cc42fc046db |
| Almanca_V64_9_B1.pdf | 86307930e543cacd1e845492e24fcc6256836521fce5e831ae0e92894103896a |
| Almanca_Cumle_Motoru_V64_9_Ana_Kitap.pdf | 1f8fba0ae5a6a8e1a1b101db5ebd41aa87d95b5ae1dd75db0d8b20c9d1453dc5 |
| Almanca_Kabul09_Denetim.json | e159823fb6c03bed16917bf8ec172cff975657a7b5edd6ce02b5c0e69ccbc5d5 |
| Almanca_Kabul09_Portre_Kaniti.png | 11deb1c019dc86eb696d86ecff1089cc206ae02290eb09f7d1152653f6b4d91e |
Sayfalar A1 894/A2 881/B1 1362/ALL 3114. Büyük dosyalar sohbet tesliminde. Denetim JSON'u 2543 yerleşimin bbox/ölçü/hash/uyarı ve regresyon ayrıntılarını içerir.
Sonraki: 14.1 Türkçe çeviri kapsamı ve 14.7 erken cevap açılması, gerçek kaynak üzerinde. 14.6 açık kalır, tam canlı görsel doğrulama yapılmadan kapatılmaz.