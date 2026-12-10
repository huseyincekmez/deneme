# Değişmez kabul kuralları
Kullanıcının onayladığı proje kuralları. Bu dosya sohbet değiştiğinde de geçerlidir.
1. Özgün 18 ana başlık ve tüm alt hedefler korunur. SARTNAME_18.md kaynak dizinidir. Kullanıcı onayı olmadan hedef daraltılmaz veya kaldırılmaz.
2. Hem PDF hem HTML gereklilikleri karşılanır. HTML birincil çalışma platformu; PDF yükümlülükleri aynen devam eder. Teknik format sınırı varsa eşdeğer çözüm için açık onay gerekir.
3. İçerik etiketi, talimat, varlık sayısı, kod yazılması veya izole test, gerçek işlevin tamamlandığı anlamına gelmez. İçerik, işlev ve tek başına kullanılabilirlik ayrı doğrulanır.
4. %100 yalnızca tüm özgün alt maddeler, her iki formatta, kanıtla doğrulandığında verilir. Payda ve doğrulanan alt maddeler kaydedilir. Veri yoksa oran bilinmiyor yazılır. Önceki tahmini yüzdeler iptal.
5. Sıcak fotogerçekçi görseller; fotoğraf tamamıyla görünür. Kırpılma, görsel/görsel veya görsel/metin çakışması, görsele yazı bindirilmesi yasak. Metin ayrı alanda. Dekoratif gereksiz görsel yok.
6. Önceki çalışır içerik, sesler, soru kimlikleri, kayıtlar ve özellikler korunur; regresyon testi zorunlu.
7. Sayfa üst sınırı kaldırıldı (V60 kullanıcı talimatı). 900–1200 sayfa artık kapanış şartı değil. Yeterlilik, okunabilirlik ve gereksiz tekrarların önlenmesi geçerli.
8. Yeni özellik veya yeni sürüm üretmek tek başına ilerleme değildir. Hedeflenen 3–4 ana başlıkta gerçek düzeltme, test ve kapanış öncelikli. Açık işi gizleme veya sürekli devretme.
9. Gerçek kullanıcı pilotu ve bağımsız dil editörü yapılmadan yapılmış denmez; 60 günlük sonuç zaman geçmeden ölçülemez. Üretim kabulü, teknik doğrulama ve öğrenme etkisi ayrı kaydedilir.
10. Her oturum başında GitHub dosyalarını oku, kaynakları doğrula, gerekli değişikliği uygula. Sonunda PROJE_DURUMU.md, ACIK_ISLER.md, DOSYA_ENVANTERI.md ve OTURUM_GUNLUGU.md güncelle; hangi alt maddeler kapandı/açık, PDF/HTML kanıtı, test, sürüm, hash, engel yaz. GitHub yazımını kontrol et. Sohbet dolsa da iş yeniden başlamaz.
11. Kullanıcıya aynı soruları sorma, küçük kararlar için onay bekleme. Hedefi değiştirecek kararlar hariç. Kullanıcıya kanıtsız kesin bitiş süresi vaat etme.
12. Kişisel veriler veya özel kayıtları herkese açık depoya koyma. Büyük paketleri güvenli depolama ve doğrulanabilir hash ile takip et.

## 13. Zorunlu yedi adımlı kapanış sırası — kullanıcı talimatı, 2026-12-04
Her ALT_MADDE_KABUL_MATRISI.md satırı için sırasıyla:
1. Özgün alt maddeyi belirle (kimlik, hedef ve kabul şartı).
2. PDF ve HTML'deki karşılığını bul (dosya/sürüm, sayfa, öğe/işlev).
3. Eksik veya hatalı özelliği tespit et. Mevcut çalışır özellikleri koru. Hata yoksa gerekçeli "değişiklik gerekmiyor" kaydı.
4. İki formatta da düzelt; gerek yoksa iki format için ayrı kanıtla gerekçelendir.
5. Gerçek işlev testi yap (ilgili formatlarda; yalnızca kaynak taraması veya izole test tam kullanım kanıtı değildir).
6. Önceki özelliklerin bozulmadığını doğrula (regresyon; içerik, ses, görsel, soru kimliği, kayıt, bağlantı).
7. Kanıtla ve maddeyi kapat (iki formatın test sonuçları, sürüm/hash, tarih, kanıt konumu).
Adımlar atlanamaz veya sıraları değiştirilemez. Bir adım başarısızsa aynı adımda kal, düzelt ve yeniden test et. Geri dönmek gerekirse ilgili adımı ve sonraki geçersiz testleri açık kaydet. Eski başarılı testler geçerli sürüme ve alt maddeye eşlenebiliyorsa kanıt olarak yeniden kullanılabilir. Fiziksel erişim/bağımsız pilot engeli varsa açık yaz; başka testle ikame ederek kapatma. Aynı anda birden çok alt madde çalışılabilir ancak her biri bu sırayı izler. Kullanıcıya her oturumda adım bazında sonuç, önceki/güncel kabul oranı, yeni kapanışlar ve açık engeller bildirilir. Her ilerleme, başarısız test dahil, GitHub'a yazılır ve geri okunarak doğrulanır. Öncelik yeni sürüm değil gerçek kapanıştır. Bu kayıt sonradan açık kullanıcı talimatı olmadan değiştirilemez.


## 14. Şişirmeden tam kapsam ve kalıcı kaynak — kullanıcı talimatı, 2026-12-06
Bu talimat önceki uygulama biçimini düzeltir; 18 özgün ana başlığı, 325 takip satırını ve yedi adımlı kabulü değiştirmez. Sayfa sayısı bir başarı ölçütü değildir; 3.555 sayfalık K34 ALL ve yaklaşık 1.000 sayfalık A1 öğrenen için uygun nihai tasarım olarak kabul edilmez. Sabit sayfa üst sınırı icat edilmez; okunabilir ve yeterli en kısa düzen amaçlanır.
- Eski sürüm kapakları, tarihsel raporlar ve teknik denetimler öğrenci kitabına eklenmez; GitHub arşivinde kalır. Yeni düzeltmeler önce mevcut ders, sözlük, cevap, oyun veya gramer öğesinde yerinde yapılır. Sona sürekli ek yığılması yasak. Yeni sayfa ancak benzersiz ve zorunlu öğretim içeriği mevcut sayfada okunabilir yerleştirilemiyorsa gerekçeyle eklenir.
- 90 ders, 180 hikâye, zorunlu alıştırma ve kelime kapsamı, dört kanal, fotoğraf ve ses, soru kimlikleri, tüm 18 başlık ve kullanıcı onaylı V3 görsel yaklaşımı korunur. Yalnız gerçekten eşdeğer gereksiz tekrar ve teknik dolgu kanıtla ayıklanır; öğretici sarmal ve aralıklı tekrar korunur. Küçük yazı, küçültülmüş fotoğraf, metin/görsel çakışması veya içerik silme ile yapay sayfa azaltma yapılmaz.
- Tek kanonik yapılandırılmış ders kaynağı hedeflenir; PDF ve HTML aynı içerikten üretilir. 90 dersin parçaları ilgili ders akışında bütünleşir; ortak sözlük, gramer, cevaplar ve tekrar işlevleri tekil referansla yönetilir. Her birleştirmede 18 başlık/alt madde eşlemesi, soru/kelime/hikâye kimlikleri, sayfa ve ses bağlantıları, görsel ve işlev regresyonu korunur. Doğrulanamayan madde kapatılmaz.
- GitHub yalnız rapor deposu değil, kalıcı kaynak ve sürüm deposu olmalıdır. Her oturumda gerçek kaynak ve kullanılabilir çıktılar için uygun GitHub sürüm varlığı veya LFS depolaması kullan, erişim ve SHA256 doğrula; yükleme başarısızsa açık kaydet. Kullanıcıdan her sohbet aynı dosyaları istemeyi normal iş akışı yapma. Büyük dosyalar veya kişisel veriler için erişim politikası ve önceki gizlilik kuralı korunur; sadece metin manifesti yazmak ham dosyanın depolandığı anlamına gelmez. Mevcut bağlantı ham PDF/ZIP yükleyemiyorsa bunu gizleme; çalışır dosya konumu doğrulanana kadar yayın tamamlanmış sayılmaz.
- Her oturumda sayfa sayısı önce/sonra ve net değişim, gerekçe, gerçek yeni kabul kapanışları ve kalıcı depolama durumu yazılır. Öncelik şişirmeden kalan 200 maddenin kanıtlı kapatılmasıdır; yalnız rapor üretmek ilerleme sayılmaz.


## 15. Oturum hedefi — kullanıcı talimatı, 2026-12-06
Her çalışma oturumunun hedefi, mevcut 200 açık alt maddeden en az 5 özgün kabul satırını iki formatta gerçekten tamamlayıp yedi adımlı kanıt zinciriyle kapatmaktır. Mümkünse daha fazla kapat. Beş soru düzeltmesini, beş dosya değişikliğini veya beş kısmi ilerlemeyi beş kabul kapanışı sayma. Hedefe erişilemediyse gerçek kapanış sayısını ve engeli açık yaz; kanıtsız kapanış yapma. 14. madde (şişirmeden tam kapsam ve kalıcı kaynak) ile 18 özgün başlık aynen geçerlidir. Yeni oturum sonunda önceki/güncel açık sayısı, kapatılan kimlikler ve kanıtlar, net sayfa değişimi ve GitHub doğrulaması bildirilir.


## 16. Önceki kanıtı yeniden kullan — kullanıcı talimatı, 2026-12-06
Daha önce kapatılmış 125 maddeyi ve önceki kısmi çalışma kanıtlarını yeniden üretme. Açık satırın tamamlanmış adımları geçerli sürüme izlenebiliyorsa tekrar etme; yalnız eksik adımını tamamla, değişen alana yönelik regresyon yap. Özellikle K11/K16/K20'deki 90 iletişim kartı için baştan senaryo yazma. Eski sohbet ve GitHub kanıtları birlikte kullanılır; rapor tekrarı yeni iş değildir. 15. kuralın beş gerçek kapanış hedefi, 14. kuralın şişirmeme şartı ve özgün 18 başlık aynen geçerli.


## 17. PDF öncelikli teslim — kullanıcı talimatı 2026-12-06
Kullanıcı açıkça PDF'yi bitir, HTML'ye sonra gerekirse bak talimatını verdi. Bu talimat eski iki-format eşzamanlı kabul şartını mevcut aktif PDF teslimi açısından değiştirir. HTML geliştirme/testi şimdilik askıda; PDF'deki gerçek kabulü HTML eksikliği nedeniyle açık tutma. 18 özgün başlık, 325 takip satırı, dilsel kapsam, önceki 125 kabul, şişirmeme, ses/görsel/içerik ve yedi adımın uygulanabilir PDF adımları korunur. Eski iki-format kazanımları ile yeni PDF-özel kabul ayrı izlenir; HTML eşdeğerliği yapılmış gibi gösterilmez. PDF standardının güvenilir desteklemediği mikrofon/fonetik otomasyonunu, cihaz farklarını, gerçek pilot ve süre şartlarını gizleme; ilgili maddeler açık/uygulanabilirlik incelemesinde kalır. Sayfa eklemek yerine mümkünse yerinde düzelt; gerçek PDF okuyucu motoruyla işlevi doğrula. Oturum başına en az 5 gerçek kabul hedefi sürer. HTML tekrar aktif olursa PDF-özel kabul kanıtı HTML kanıtı değildir.


## 18. Oturum başına 10 gerçek alt madde hedefi — kullanıcı talimatı, 2026-12-06
Kullanıcının son talimatı: tek oturumda hedef 10 madde kapamaktır. Bu sayı 15, 16 ve 17. kurallardaki eski 5 kapanış hedefinin yerine geçer. Her çalışma oturumunda 10 özgün açık kabul satırının gerçek PDF üretim/işlev ve yedi adım zinciriyle kapatılması hedeflenir. Kısmi işler, test adedi, soru adedi veya dosya değişikliği kapanış sayılmaz; doğrulanamayan maddeler açık kalır. HTML askıda (kural 17). K54 doğrulanmış başlangıç: 192/325 kapalı, 133 açık; sonraki 10 gerçek kapanış hedefi 202/325 kapalı, 123 açık. Bu hedef güncellemesi kendi başına eğitim maddesi kapanışı değildir. Şartnamenin 18 özgün eğitim başlığı ve diğer koşullar değişmedi.


## 19. Son 30 kabul maddesi — kullanıcı talimatı, 2026-12-07
K73 başlangıcında 295/325 kabul ve 30 açık madde var. Tamamlama hedefi kalan 30 özgün kabul satırının tamamıdır; ders başlangıç kolaylığı veya yeni sürüm sayısı hedefin yerine geçmez. Her satırda ilgili özgün gereklilik uygulanır ve yedi adımlı kanıt zinciriyle doğrulanır. PDF önce tamamlanır; HTML karşılığı şart olan son kapanışlarda gerçek HTML kanıtı da gerekir. Bağımsız editör, gerçek öğrenci pilotu ve 60 günlük sonuçlar gerçekleştiğinde kendi kanıtlarıyla kapatılır. Her oturumda sonuca ulaşılabilen satırlar kapatılır ve yalnız eksik doğrulama adımları yeniden ele alınır. 325/325 doğrulanmadan proje tamamlandı olarak yayımlanmaz.


## 20. HTML son aşamada — kullanıcı talimatı, 2026-12-07
Kalan PDF ders içeriği ve PDF işlevi maddeleri önceliklidir. HTML geliştirme, tarayıcı testi ve biçimler arası kabul en son aşamaya bırakılır. Yalnız PDF için doğrulanan maddeler PDF kapsamıyla kayda alınır. HTML eşdeğerliği ile bağımsız editör, gerçek öğrenci pilotu ve 60 günlük takip kendi kanıtlarıyla değerlendirilir.


## 21. Tek oturumda asistanın PDF işleri — kullanıcı talimatı, 2026-12-07
Bu oturumun bitiş koşulu, kullanıcı katılımı veya HTML gerektirmeyen tüm açık PDF kabul işlerinin tek oturumda tamamlanmasıdır. Her satırın PDF uygulama ve doğrulama kısmı sonuca ulaştırılır; gerekli kanıt alındığında PDF kapsamında kapatılır. Kullanıcının veya bağımsız insanların katılımı, gerçek pilot ve süreye bağlı sonuçlar ile HTML işleri ayrı izlenir ve bu oturumun iş kapsamına girmez. Karışık satırlarda asistanın yapabileceği PDF işi tamamlanır ve dış doğrulama açık kalır. Teknik engel varsa somut kanıtı ve hangi özgün koşulu engellediği kaydedilir. Kanıtsız kapanış yapılmaz.


## 22. Oturum başına beş gerçek kabul hedefi — 2026-12-07
Kullanıcının son talimatı: her oturumda 5 açık maddeyi gerçekten kapatmaya çalış. Önceki 10/tek oturumda tüm PDF işlerini bitirme kota talebinin yerine geçer. Özgün 325 madde, 7 adım, PDF önce/HTML son aşamada, kanıt ve regresyon koşulları değişmez. 5'e ulaşılmazsa doğrulanmış gerçek sayı ve engeller yazılır; sahte kapanış yapılmaz. Bağımsız editör, fiziksel cihaz, gerçek öğrenci ve 60 günlük süre gereklilikleri ayrı kalır.

## 23. Oturumu tam kullan ve gerçek kapanıştan sonra bildir — kullanıcı talimatı, 2026-12-07
PDF öncelikli çalışma oturumunda erişilebilir süreyi ve yetkili çalışma yollarını kullan. Önceki geçerli kanıtları yeniden kullanarak yalnız eksik adımları tamamla, doğrula ve gerçek bir alt madde kapanana kadar rutin ara durum mesajı veya kısmi sonuç gönderme. İlk kapanışta durma. Bu oturum için verilen hedefe (son açık talimat: 6 gerçek kapanış) ulaşmak ve yapılabilir kalan işleri tamamlamak için çalışmayı sürdür. Bir madde engelliyse aynı işi tekrar raporlamak yerine kapanabilir diğer maddelere geç. Ancak yapılabilir hiçbir yol kalmadığında, zorunlu dış bağımlılığı veya somut teknik engeli kısa biçimde bildir. Yedi adımlı kabul, kanıt, regresyon ve HTML’nin en son aşamaya bırakılması geçerlidir. Kısmi çalışma ve raporlar kapanış sayılmaz.

## 24. Kitabın tamamını tara ve devam talimatı beklemeden kapat — kullanıcı talimatı, 2026-12-08
Güncel kitabın tamamını ve ilgili kabul matrisini esas al. Tespit edilen eksiklerin tüm tekrarlarını bul, kaynağında düzelt, regresyonu doğrula ve kanıtı yeterli özgün maddeleri kapat. Tek sayfa düzeltmesi, sürüm numarası veya rapor oturumun bitiş ölçütü değildir. Yetki ve araçlar elverdiği sürece bir sonraki açık işe doğrudan geç ve oturumun kullanılabilir süresini değerlendir. Önceki sayısal oturum hedefleri üst sınır değildir. HTML son aşamada kalır. Yedi adımlı kabul ve gerçek dış doğrulama koşulları geçerlidir.

## 25. Üç öncelikli kabul — 2026-12-08
Önceki doğrulamalar kullanılarak 10.6 sözlük ve 17.EK.01 dil/soru-cevap tamamlanır ve 17.EK.04 PDF–HTML eşdeğerliği doğrulanır. Kullanıcının çalışmasına, fiziksel cihazına, bağımsız editöre ve gerçek öğrenci pilotuna bağlı diğer beş satır sonraya bırakılır. Dosya ve örnek düzeltmeleri özgün madde kapanışı olarak sayılmaz.

## 26. Sonlandırma talimatı — 10.12.2026
17.EK.01 için kullanıcı mevcut kanıtlar üzerinden iç üretim kapanışı istemiştir. Somut hata giderilir; yeni varsayımsal kontrol döngüsü açılmaz. Bu karar bağımsız editör, fiziksel cihaz veya gerçek kullanıcı kanıtının yerine geçmez. Kanıtlı teknik kabul ile kullanıcı talimatıyla kapanış ayrı sayılır.

## 27. Sözlük sonlandırma talimatı — 10.12.2026
10.6 da mevcut kanıtlar üzerinden kullanıcı talimatıyla iç üretim kapsamında kapatılır. K147'de doğrulanmamış iki ses kontrolü geçti sayılmaz; bağımsız fonetik ve cihaz oynatma gereksinimleri ilgili açık satırlarda korunur. 26. kuraldaki ayrı takip geçerlidir.

## 28. PDF–HTML sonlandırma talimatı — 10.12.2026
17.EK.04 mevcut kanıtlar üzerinden kullanıcı talimatıyla iç üretim takibinde kapatılır. 5/8 kanıtlı kontrol değişmez; gerçek oynatma, tarayıcı etkileşimi/kayıt ve tam semantik eşdeğerlik doğrulanmış sayılmaz. 26 ve 27. kuralların ayrı takip ilkesi geçerlidir. 02.5, 14.9, 17.EK.06, 18.03 ve 18.04 açık kalır.
