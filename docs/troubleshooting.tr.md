# Sorun giderme

[Ana sayfa](../README.tr.md) · [English](troubleshooting.md)

## Sık karşılaşılan sorunlar

| Sorun | Kontrol edilecekler |
| --- | --- |
| Giriş yapılamıyor | Aynı hesabı Vestel uygulamasında kontrol edin. Geçici sunucu hatasında yeniden denemeden önce bekleyin. |
| Home Assistant yeniden giriş istiyor | Entegrasyonun giriş istemini güncel Vestel hesap bilgilerinizle tamamlayın. |
| Bir cihaz görünmüyor | Seçili evi, cihaz bağlantısını ve [desteklenen bağlantı türlerini](device-families.tr.md) kontrol edin. **Ayarlar → Sistem → Onarımlar** bölümündeki bildirimlere bakın. |
| Bir kontrol kullanılamıyor | Cihaz panelinden uzaktan kontrolü etkinleştirin. Seçili program, mod veya çalışma aşaması ayarı sınırlayabilir. |
| Değişiklik geç görünüyor | Sonraki bulut güncellemesini bekleyin. Yedek durum sorgusu yaklaşık 45 saniyede bir çalışır. |
| Komut kabul edildi ancak doğrulanmadı | Yeniden denemeden önce cihazı veya resmî uygulamayı kontrol edin. Komutlar otomatik tekrar gönderilmez. |
| Tanılama veya tüketim varlığı görünmüyor | Cihazın varlık listesinden etkinleştirin. Bu varlıklar varsayılan olarak devre dışıdır. Her modelde tüketim geçmişi bulunmayabilir. |

## Sorun bildirme

Bir [hata kaydı açarken](https://github.com/halilyildiz/vestel-smart-life-home-assistant/issues) şunları ekleyin:

- Entegrasyon ve Home Assistant sürümleri.
- Cihaz modeli ve varsa Wi-Fi yazılım sürümü.
- Sorunu tekrarlayan adımlar.
- Beklenen ve gerçekleşen davranış; resmî uygulamada farklı bir sonuç olup olmadığı.

Gerekirse entegrasyon menüsünden tanılama dosyasını indirin. Eklemeden önce dosyayı inceleyin. Parola, token, MAC adresi, seri numarası veya maskelenmemiş kayıt paylaşmayın.

## Gizlilik

Hesap bilgileri Home Assistant'ın entegrasyon yapılandırmasında saklanır ve kimlik doğrulamak için üreticinin bulutuna gönderilir. Yapılandırma dosyalarını ve yedekleri koruyun. Entegrasyon, hesap bilgilerini depoya veya geliştiriciye göndermez.

Tanılama; seçili model/yazılım bilgilerini, özellik tanımlarını, cihaz durumunu ve komut sonuçlarını içerir. Bilinen hassas değerler maskelenir; üreticinin yeni alanları özel bilgi içerebileceği için dosyayı inceleyin.

Güvenlik açıklarını özel olarak bildirmek için [SECURITY.md](../SECURITY.md) belgesini kullanın.

## Entegrasyonu kaldırma

**Ayarlar → Cihazlar ve hizmetler** bölümünden entegrasyon kaydını kaldırın. Ardından Marketplace'ten indirilen paketi kaldırıp Home Assistant'ı yeniden başlatın. Varlıkları kullanan otomasyonları güncelleyin. Cihazlar resmî Vestel uygulamasında eşleştirilmiş olarak kalır.
