# Geliştirme

[Ana sayfa](../README.tr.md) · [English](development.md)

## Kapsam

0.4.0; AC, WD, DW, RF, WM, FD, TD ve OV legacy-register ailelerini destekler. [Cihaz aileleri ve protokol davranışı](device-families.md).

JSON/HCA, Tuya/Dreame, televizyon, şarj istasyonu ve fırının Şef oturumu adaptörleri bu sürümün dışındadır. Yeni bağlantıları mevcut adaptörlerin bakımından ayrı geliştirin.

## Mimari

- API istemcisi kimlik doğrulamayı ve üreticinin REST isteklerini yönetir.
- Koordinatör cihazları keşfeder, özellik tanımlarını önbelleğe alır ve durumu günceller.
- Aile adaptörleri uygulamaya özgü register davranışlarını doğrulanmış tanımlara dönüştürür.
- Varlık platformları yerel Home Assistant tanımlarıyla kontrol ve durum sunar.
- MQTT durum olayları güncel REST okuması ister; canlı bağlantı kesilirse düzenli sorgulama devam eder.

Komutlar cihaz başına sırayla yürütülür. Her işlemden önce meta veriler ve durum okunur. Model/yazılım değişirse özellikler doğrulamadan önce yenilenir. Bit alanı değişiklikleri komşu ayarları korur. Geri okuma ilgili alanları veya beklenen durum geçişini doğrular; kabul edilmiş komut otomatik tekrar gönderilmez.

Bozuk cihaz kayıtları diğer cihazları durdurmaz. Henüz desteklenen cihazı olmayan hesaplar yeni cihazları keşfedebilmek için yüklü kalır. Kaldırılan cihazlar kayıt defterinden silinmek yerine kullanılamaz olur.

İsteğe bağlı tüketim geçmişi arka planda alınır ve cihaz kontrollerini geciktirmez. Teknik tanılama ve tahmini tüketim varlıkları varsayılan olarak devre dışıdır.

## Doğrulama

Depo kökünde çalıştırın:

    python -m unittest discover -s tests -v

GitHub Actions; test kümesini, Home Assistant hassfest ve Marketplace doğrulamasını çalıştırır.

Testler sentetik cihaz/register örnekleri ve asgari bir Home Assistant çalışma ortamı kullanır. APK model tanımları yerel olarak incelenir; APK, uygulamanın ayrıştırılmış kaynakları ve ham ev kayıtları dağıtılmaz. Uygulamadan çıkarılan çağrı yolları uyumluluk belgesindedir.

## Uyumluluk ve katkılar

Entegrasyon alanını, mevcut benzersiz kimlikleri ve durum anahtarlarını koruyun. Değer uydurmak yerine modelin özellik sınırlarını ve ilgili uygulama akışını kullanın.

Yeni model desteğinde maskelenmiş keşif/durum örnekleri, bağlantı/aile bilgisi ve eklenen davranış için bir regresyon testi sunun. Hesap bilgilerini, kişisel tanımlayıcıları veya imzalı adresleri depoya eklemeyin.

Son kullanıcı adımlarını İngilizce/Türkçe README ve rehberlerde tutun. Gözlenebilir davranışı ve desteklenen özellikleri açıklayın; protokol ayrıntılarını geliştirici belgelerine koyun.
