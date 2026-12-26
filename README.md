# Pasaparola soru bankası

Pasaparola mobil uygulamasının herkese açık, çevrimdışı kullanılabilen soru bankasıdır. questions.json ve version.json aynı dizinde bulunur.

## Güncelleme

1. questions.json içindeki soruları düzenleyin. Her sorunun benzersiz bir id değeri ve cevabıyla başlayan bir letter değeri olmalı.
2. questions.json içindeki version değerini artırın.
3. version.json içindeki version değerini eşitleyin ve sha256 alanını questions.json dosyasının SHA-256 özetiyle güncelleyin. macOS üzerinde shasum -a 256 questions.json komutunu kullanabilirsiniz.
4. İki dosyayı aynı commit içinde gönderin.

Kategori değerleri bilim, tarih, cografya, spor ve genel olabilir.

## Kaynaklar ve lisans

Soru veritabanı ODbL 1.0 kapsamında sunulur. Ülke verileri mledoze/countries projesinden uyarlanmıştır. Element verileri için ISC bildirimi de dahildir. Kaynak adresleri SOURCES.txt dosyasındadır. Lisans metinleri LICENSE-ODbL.md ve LICENSE-ISC.txt dosyalarındadır.
