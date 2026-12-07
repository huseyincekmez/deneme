# K66 PDF kanıtı ve kurtarma


## 2026-12-07 K66 — 205/325 (%63,08), 120 açık, +0
K65 tam dosya SHA-256 doğrulandı. 05.11.A1–05.30.B1 arasındaki 60 yeni senaryoda görev, Almanca model ve Türkçe karşılık incelendi. 10 senaryoda 11 Türkçe satır düzeltildi (fiziksel s. 3108, 3110–3115, 3117). Nihai K66 üzerinde 90/90 PDFium alanında tıklama, yazma, kaydetme ve yeniden açma ile 180/180 gidiş-dönüş hedefi PASS. Sekiz sayfada değişiklik alanı dışı piksel farkı sıfır; bağlantılar, widget'lar, katalog ve K65 bayt öneki korundu. 3542→3542 sayfa. 90 senaryoda bağımsız editör ve gerçek öğrenci uygulaması açık; yeni kabul 0. Önceki 125 iki-format ve 80 PDF-özel kabul geçerli; HTML askıda. Ayrıntı ve kurtarma: kanitlar/KABUL_66.md.

Tam PDF: 260682717 bayt, SHA-256 051ffcf7c8f8715f6ce5502f6e9fd065dd44e93b1febead3a558f9be25ca8f06.
Drive proje klasörü: https://drive.google.com/drive/u/0/folders/1NA8yB_ip1RI1F_hhPc8IIcEyLGznGQdQ
Dört parçayı, manifesti ve kurtarma betiğini aynı klasöre alın. `python K66_geri_yukle.py` parçaları doğrular ve tam PDF'yi oluşturur. Birleştirme yerelde uygulandı ve özgün K66 ile bayt eşitliği doğrulandı. Alternatif: doğrulanmış K65 baytlarının sonuna K66_PDF_delta.bin eklenebilir. Drive SHA-256 geri okuma: 8/8.

| Dosya | Bayt | SHA-256 |
|---|---:|---|
| Almanca_K66_Senaryo_PDF_Aday.pdf.part00 | 73400320 | f0e7ec995e0d5fa229c47a56cf488c801871f151785bb378a1c235a8bccca564 |
| Almanca_K66_Senaryo_PDF_Aday.pdf.part01 | 73400320 | e3c1c3e1a276bec05c6c4ca877846ae7818d72b07c4875f3d722a058998a202e |
| Almanca_K66_Senaryo_PDF_Aday.pdf.part02 | 73400320 | 611411d2ba30d976ab7f8b935619cee37a065569133d28d5c3ad0e3002013c8b |
| Almanca_K66_Senaryo_PDF_Aday.pdf.part03 | 40481757 | 779d41a2fd99c61b902b4efde489d8f113cd47b0e344390c5e1a426f2f4ded68 |
| K66_PDF_delta.bin | 868613 | 0bd008ea4e994826c675e34cd715c805d6b1b47929ecb2d80edcadfc44d4b800 |
| K66_Kanit_ve_Uretim.zip | 647347 | 6a4c55cff4248f123f95fedecbcb829159592e9436a9f56b61a816df0b761cc9 |
| K66_geri_yukle.py | 1237 | d79b1063fd1dfabd77860a07fd34128f7f37c5f46199a702a489a76fe2cfc34f |
| K66_parcalar.sha256 | 424 | 7c5e2c7cc318acb0abde271be91710e2148f5671e4d666ac5b019c7aebbbf388 |
