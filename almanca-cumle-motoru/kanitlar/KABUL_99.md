# K99 · Tam PDF dağıtımı ve baskı önizleme kontrolü

K99’da K98 PDF’nin tam bayt dizisi dört Drive parçası olarak yayımlandı, dört SHA-256 değeri Drive metadata üzerinden doğrulandı. PDFium ile 3.802/3.802 sayfa gri tonlu ve anotasyonsuz oluşturuldu, boş çıktı yok. 1.400 kenar sinyali grafik/renk dahil ham tarama sonucudur. Metin kutusu taramasında 960.944 sözcük içinde sayfa kenarına 3 pt’den yakın kutu yok. Fiziksel baskı, cihaz uyumluluğu ve tam kabul ayrı açık. Toplam 313/325, 12 açık.

Dört parçayı aynı klasöre indir. Birleştirme komutu Linux/macOS için `cat Almanca_K98.pdf.part-0[0-3] > Almanca_K98.pdf`. Windows için aynı klasörde [Birleştirme betiği](K98_Birlestir.ps1) çalıştırılabilir.

Tam PDF SHA-256 `ad6459c3ecde5f5b191c64d9d9097bcde7f1d48e4ccddc3ce346692b7bade4f3`.

| Parça | SHA-256 |
|---|---|
| [Almanca_K98.pdf.part-00](https://drive.google.com/file/d/1kY9KZ-mKh15Ulfs9b0rkSATSJXqvCOyF/view?usp=drivesdk) | `32e952a3b69704ef4bbaaccbe4b7ecc73a2c6c5b316ae4e185b238ca6b2f06fd` |
| [Almanca_K98.pdf.part-01](https://drive.google.com/file/d/1Woq2vDL0sBxJ_Mm3_RUlOfOKYs-hBvSk/view?usp=drivesdk) | `bf071e3db125e04c6f806e7b48771b9ef29ffeda54669eea7e77d9470f63c0e0` |
| [Almanca_K98.pdf.part-02](https://drive.google.com/file/d/1fqqKSIIEb7URkcNynr2G91C7GfMPV7AR/view?usp=drivesdk) | `86802bea73239c5ec839b1cc53b9d5f429a4a117d37591b793a8120b917d0760` |
| [Almanca_K98.pdf.part-03](https://drive.google.com/file/d/1n9f8H-9cbOgFTwz8QCnONgjr2o4S2awU/view?usp=drivesdk) | `6e682044f7ae492a25f3600633fabb1d7b03309fa12d6af48f19cf3611f75ce7` |
