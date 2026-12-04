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
