# Kabul oturumu 03 – 2026-12-04
Başlangıç V65.2 HTML / V64.2 ALL+A1+A2+B1; 5/5 SHA256 envanterle eşleşti. GitHub şartname, kilitli kurallar ve önceki devir belgeleri okundu. Hedef: 12.01.A1/A2/B1, 12.02.A1/A2/B1, 12.03.A1/A2/B1. İlgili 03.5 ve 17.EK.04 kısmi kanıt. Özgün sayısal hedefler değiştirilmedi; pedagojik, dilsel, fonetik ve platform işlevleri ayrı maddelerde açık kalır.

## Yedi adım
1. Özgün hedef: her seviye 30 ana ve 30 mini hikâye; ana okuma uzunluğu A1 150–250, A2 250–450, B1 450–800 Almanca kelime.
2. Gerçek HTML DOM, 90 özgün ders, 90 seçilmiş ana okuma rotası, 32 mevcut V58 devam sahnesi, üç PDF cilt ve birleşik PDF eşlendi. 639 özgün ana hikâye metin birimi ve 268 mini hikâye metin birimi gerçek ders aralığında iki PDF edisyonuyla eşleşti. 90 özgün ana ve 90 mini ayrı metin, kendi gruplarında 90 benzersiz. Seçili uzun okumalar da 90 farklı kimlik.
3. Doğrudan ana Almanca metin sayımı: A1 19/30, A2 20/30, B1 19/30 aralıkta; 32 kısa metin. Eski iki parçanın sayısal toplamı tek ana okuma yerine geçmez. Ayrıca A2 cildinde read22-A2 ve read23-A2 ikinci sayfaları yoktu (ALL 1185 ve 1238 mevcut). B1'de iki ilk eşleşme uyarısı sayfa sınırında bölünen cümleydi.
4. 32 mevcut devam sahnesi HTML'de kendi ana hikâyesinin story-column içine taşındı (önceki sahne düğümü/kimliği, ses, Türkçe, görev ve bağlantıları korundu, kopya oluşturulmadı). PDF'de aynı özgün Almanca ve Türkçe metinler tek sürekli iki dilli tam ana okuma olarak yeniden dizildi, 62 sayfa. Eski sayfa referanslarını bozmamak için yeni sayfalar kitap içinde sona eklendi, dersin başlangıç sayfasından görünür doğrudan bağlantı, her yeni sayfadan geri dönüş ve yer imi sağlandı. Eski kısa hazırlık ve tarihsel devam sayfaları PDF'de korunmuştur; yeni içerik veya yeni olay uydurulmadı, bu kopyalar kapasiteye ek hikâye olarak sayılmaz. İki mevcut MP3 tam okuma başında eklendi. A2 eksik iki kaynak sayfası aynı ALL sayfalarından geri alındı, A2 336→679 ve 347→680 çift yönlü bağlantı. Diğer 58 metin ve 90 yan hikâye değişiklik gerektirmedi; korunup yeniden test edildi.
5. 32 tam okumanın 64 PDF edisyon kopyasında gerçek iki dilli sayfa metni kaynakla eşleşti, Almanca bağımsız kelime sayısı aralıkta. 58 eski seçili uzun okumanın gerçek PDF paragraf/cümle eşleşmesi tamamlandı (A2 iki eksik sayfa restore sonrası; B1 iki cümle sayfa sonu/başı doğrulandı). 90 ana + 90 mini gerçek HTML Almanca düğümü bağımsız WeasyPrint statik renderer ile render edildi: 187 sayfa, 180/180 görünür Almanca metin ve kelime sayısı eşleşti. Bu test yalnız sayısal/statik içerik kabulüdür; tam HTML uygulaması, mikrofon, JS etkileşimi ve PDF okuyucuda MP3 oynatma testi değildir. 90/90 seçili ana okuma uzunluğu iki PDF edisyonu ve HTML ile doğrulandı. 124 yeni okuma sayfası (62×2) gerçek PDF renderer ile açıldı; iki restore sayfası da render edildi. A1 ve B1 örnek tam okuma sayfaları gözle incelendi. B1 uzun tablo sayfa bölünmesinde tekrar sütun başlığı oluşabilir; metin bütünlüğü ve görsel okunabilirlik örneğinde kayıp yok.
6. HTML ZIP 7791/7792 dosya bayt eşit, CRC PASS; tek değişen ana HTML. ID, data-id, data-say, src çoklukları ve script metinleri eşit. Dört PDF'de 4882 eski sayfanın bütün orijinal içerik akışları ve baytları korundu; 4816 sayfa içerik akışları değişmedi, 66 eski sayfaya yalnız yeni okuma bağlantısı eklendi (64 + A2 restore 2). Değişen sayfalarda bağlantı alanı dışı 0 farklı piksel; 2 restore sayfasında kaynak görüntüsü alan dışı 0. Eski yer imi listesi, önceki bağlantılar, ek annotation nesneleri korundu. 2004 önceki dosya eki gerçek payload baytı karşılaştırması PASS (A1 289, A2 286, B1 427, ALL 1002). 128 yeni MP3 fiziksel eki kaynak baytı ile eşit (64×2). A2 ikinci işlem 678 önceki sayfanın içerik akışı ve annotation kimlikleri, link adetleri doğrulandı. İlk HTML ZIP nesnesini yazım sonrası tekrar okumada ZipInfo mutasyonu nedeniyle BadZipFile uyarısı, kaynak yeniden açılarak düzeltildi, CRC/bayt testleri geçti. İlk B1 tablo satır yüksekliği LayoutError, satır içi sayfa bölümüyle çözüldü. İlk PDF içerik akışı önek testi q/Q sarıcıları nedeniyle başarısız, eski akışların sırası ve baytları korunmuş olarak yeniden test edildi. İlk ek payload testinde geçici sayfa nesnesi hatası, kalıcı page referansı ile tekrar PASS. İlk rota ölçümü yanlış paragraf seçicisi ve ilk B1 sınır testi yanlışlıkları giderildi, hatalı sonuçlar kullanılmadı.
7. Yalnız dokuz özgün SAYISAL/STATİK içerik satırı için kapanış: 12.01.A1/A2/B1, 12.02.A1/A2/B1, 12.03.A1/A2/B1. Bu maddelerin gerçek kabul testi sayı/benzersizlik/kelime ölçümü ve iki format gerçek metin/render eşitliğidir; interaktif işlevleri kapsam dışı bırakmak değil, ayrı ilgili şartname satırlarında açık bırakmaktır. Tam HTML navigasyonu/kalıcı kayıt/mikrofon/oynatma, CEFR, hikâye tutarlılığı, dilbilimsel kalite ve ana/yan hikâye pedagojik bütünlüğü kapanmadı. 03.5 ve 17.EK.04 kısmi kanıt. Başlık 12: 9/28, genel 9/325 (%2,77), 316 açık (309 doğrulama açık, 7 düzeltme/inceleme açık); 0/18 tüm alt maddeleri kapalı ana başlık ve 0/15 tüm iş grubu.

## Tam ana okumalar: konum ve uzunluk
| ID | Önce | Sonra | Cilt PDF sayfa | ALL sayfa |
|---|---:|---:|---|---|
| START | 51 | 162 | 708 | 2445 |
| A1-PHARMA | 91 | 166 | 709 | 2446 |
| A1-TELEFON | 89 | 160 | 710 | 2447 |
| A1-POST | 90 | 164 | 711 | 2448 |
| A1-AUTO | 101 | 158 | 712 | 2449 |
| A1-AMT | 87 | 156 | 713 | 2450 |
| A1-HOTEL | 91 | 159 | 714 | 2451 |
| A1-NOT | 84 | 151 | 715 | 2452 |
| A1-FAMILIE | 103 | 161 | 716 | 2453 |
| A1-KLEID | 108 | 159 | 717 | 2454 |
| A1-SICH | 111 | 162 | 718 | 2455 |
| A2-PHARMA | 125 | 254 | 659–660 | 2456–2457 |
| A2-TELEFON | 104 | 255 | 661–662 | 2458–2459 |
| A2-POST | 117 | 251 | 663–664 | 2460–2461 |
| A2-AUTO | 176 | 261 | 665–666 | 2462–2463 |
| A2-AMT | 112 | 263 | 667–668 | 2464–2465 |
| A2-HOTEL | 122 | 256 | 669–670 | 2466–2467 |
| A2-NOT | 125 | 257 | 671–672 | 2468–2469 |
| A2-FAMILIE | 172 | 255 | 673–674 | 2470–2471 |
| A2-KLEID | 126 | 258 | 675–676 | 2472–2473 |
| A2-SICH | 175 | 255 | 677–678 | 2474–2475 |
| B1-PHARMA | 184 | 471 | 1074–1075 | 2476–2477 |
| B1-TELEFON | 194 | 468 | 1076–1078 | 2478–2480 |
| B1-POST | 208 | 476 | 1079–1081 | 2481–2483 |
| B1-AUTO | 286 | 489 | 1082–1084 | 2484–2486 |
| B1-FREUND | 198 | 474 | 1085–1086 | 2487–2488 |
| B1-AMT | 150 | 477 | 1087–1089 | 2489–2491 |
| B1-HOTEL | 243 | 505 | 1090–1092 | 2492–2494 |
| B1-NOT | 212 | 497 | 1093–1095 | 2495–2497 |
| B1-FAMILIE | 304 | 481 | 1096–1098 | 2498–2500 |
| B1-KLEID | 228 | 495 | 1099–1101 | 2501–2503 |
| B1-SICH | 286 | 473 | 1102–1104 | 2504–2506 |

## Güncel dosyalar
| Dosya | SHA256 |
|---|---|
| Almanca_V65_3_Sesli_HTML.zip | 5fcfa2551e5b84324b1a49a46d772d08025a3fcebba5ccb838710d3ecdca5cf9 |
| Almanca_V64_3_A1.pdf | 1ecd1ffbe8d4020914bb5cb4cecb08ddf6a2aad6286f7650fc4e05b009a3be30 |
| Almanca_V64_3_A2.pdf | 9775d10bb20663f487fd6f5dc6a5f6d23f254654c751f67f7663d64e1f1ed574 |
| Almanca_V64_3_B1.pdf | 517df4ceec0764f76890b619ecd1d2a6cd587dae0a74a21c78a7b16d1b4bf8d0 |
| Almanca_Cumle_Motoru_V64_3_Ana_Kitap.pdf | bab8e4300617b60074bdfea490ed476b04a1da8648253dfed9b6b4fee8489d9c |
| Almanca_Kabul03_Denetim.json | af59e95c33771d71632246dec44bda6dae6cafed16e8eb4e2a027e1ffa7a4dd6 |
| static_html_reading_test.pdf (yalnız 180 metin için izole statik render kanıtı) | 2e4d92e6c9f533e0ed8ed7bc782b7a50c96eadacec40fd2c59d65695c1890c13 |
Sayfa sayıları A1 718, A2 680, B1 1104, ALL 2506. A2 restore sayfaları 679–680. Eğitim paketleri sohbet tesliminde; GitHub'a büyük baytlar aktarılmadı. Ayrıntılı 90 ders, 90 rota ve 32 tam okuma metin/konum/hash/test kanıtı JSON dosyasında.

## Sonraki somut iş
12.01–03 sayısal kabul satırlarını gereksiz tekrar etme; regresyonda koru. Kalan 12.04–12.10: benzersiz kelimeler, gerçek görev sayıları ve seviye ciltlerinin bağımsız içeriği. I09 dil zorluğu/olay kronolojisi açık. I13 A2 iki eksik sayfa düzeltildi ancak tüm PDF/HTML eşitliği açık. Gerçek HTML runtime/politika engeli ve PDF okuyucu ses oynatma açık; politika atlatılmayacak.
