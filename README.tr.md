# Vestel Smart Life

Vestel ev aletlerinizi Home Assistant üzerinden yönetin. Ayarları değiştirin, program seçin ve cihazların durumunu tek yerden takip edin.

[English](README.md) · [Kurulum](#kurulum) · [Sorun giderme](docs/troubleshooting.tr.md) · [Sürüm notları](https://github.com/halilyildiz/vestel-smart-life-home-assistant/releases)

[![Doğrulama](https://github.com/halilyildiz/vestel-smart-life-home-assistant/actions/workflows/validate.yaml/badge.svg)](https://github.com/halilyildiz/vestel-smart-life-home-assistant/actions/workflows/validate.yaml)

**Vestel Akıllı Yaşam / Smart Life** için bağımsız bir topluluk entegrasyonudur. Vestel'in resmî ürünü değildir ve Tuya Smart Life uygulamasına bağlanmaz.

## Desteklenen cihazlar

| Cihaz | Kontroller ve durum bilgileri |
| --- | --- |
| Klima | Mod, sıcaklık, fan, desteklenen ek özellikler ve zamanlayıcılar |
| Çamaşır makinesi | Programlar, yıkama seçenekleri, başlatma/duraklatma ve ilerleme |
| Kurutmalı çamaşır makinesi | Programlar, yıkama/kurutma seçenekleri, başlatma/duraklatma ve ilerleme |
| Bulaşık makinesi | Programlar, seçenekler, başlatma/duraklatma/iptal ve ilerleme |
| Buzdolabı ve çok bölmeli buzdolabı | Bölme sıcaklıkları, modlar ve desteklenen ayarlar |
| Kurutma makinesi | Programlar, kurutma seçenekleri, gecikme, başlatma/duraklatma/devam ve ilerleme |
| Fırın | Manuel pişirme programları, sıcaklık, süre, hızlı ısıtma, güç ve başlatma/durdurma/devam |

Cihazlar önceden Vestel uygulamasıyla eşleştirilmiş olmalıdır. Kullanılabilen özellikler modele, programa ve uzaktan kontrol iznine bağlıdır. İnternet bağlantısı gerekir.

Destek, Vestel'in legacy bulut bağlantısını kullanan cihazları kapsar. Diğer bağlantı türleri, robot süpürgeler, televizyonlar, şarj istasyonları ve fırının Şef tarif akışları dahil değildir. [Uyumluluk ayrıntıları](docs/device-families.tr.md).

## Kurulum

**Home Assistant 2026.11.0 veya sonrası**, Marketplace ve bir Vestel uygulaması hesabı gerekir.

1. **Marketplace**'i açın ve **Vestel Smart Life** aratın.
2. Entegrasyonu açıp **İndir** seçeneğini kullanın.
3. Home Assistant'ı yeniden başlatın.
4. **Ayarlar → Cihazlar ve hizmetler → Entegrasyon ekle** bölümünde **Vestel Smart Life** aratın.
5. Vestel hesabınızla giriş yapıp evinizi seçin.

Desteklenen cihazlar otomatik eklenir. YAML yapılandırması gerekmez. Arayüz İngilizce ve Türkçeyi destekler.

## Kullanım

**Ayarlar → Cihazlar ve hizmetler → Vestel Smart Life** bölümünden bir cihaz seçin. Kontrol ve sensörleri Home Assistant'ın kart düzenleyicisiyle panonuza ekleyebilirsiniz.

- Gereken cihazlarda panel üzerinden uzaktan kontrolü etkinleştirin.
- Bazı ayarlar yalnızca program seçimi sırasında veya uygun çalışma modunda kullanılabilir.
- Yeni eşleştirilen cihazlar otomatik bulunur. Buluttaki değişikliklerin görünmesi kısa bir süre alabilir.
- Teknik tanılama ve tahmini tüketim varlıkları varsayılan olarak devre dışıdır. İhtiyacınız olanları cihazın varlık listesinden etkinleştirebilirsiniz. Tüketim değerleri tahmindir; sayaç ölçümü değildir.

## Güncelleme

Marketplace üzerinden güncelleyin ve Home Assistant'ı yeniden başlatın. Mevcut kaydı koruyun; yeniden kurulum gerekmez. 0.3.0 öncesinden yükseltiyorsanız veya başka bir entegrasyondan geçiyorsanız [güncelleme rehberini](docs/upgrading.tr.md) okuyun.

## Yardım ve gizlilik

[Sorun giderme rehberine](docs/troubleshooting.tr.md) bakın. Hata bildirmek için entegrasyon/HA sürümleri, cihaz modeli ve sorunu tekrarlayan adımlarla bir [hata kaydı açın](https://github.com/halilyildiz/vestel-smart-life-home-assistant/issues).

Hesap bilgileri Home Assistant'ta saklanır ve üreticinin bulutuna bağlanmak için kullanılır. Yapılandırma dosyalarınızı ve yedeklerinizi koruyun. Tanılama dosyalarını paylaşmadan önce inceleyin. Güvenlik bildirimleri için [SECURITY.md](SECURITY.md) belgesini kullanın.

## Belgeler

- [Sorun giderme](docs/troubleshooting.tr.md)
- [Güncelleme ve geçiş](docs/upgrading.tr.md)
- [Gelişmiş işlemler](docs/advanced.tr.md)
- [Uyumluluk](docs/device-families.tr.md)
- [Geliştirme](docs/development.tr.md)

## Lisans ve katkılar

[MIT lisansıyla](LICENSE) yayımlanır. [Mehmet Aktaş'ın Vestel Smart Home entegrasyonunu](https://github.com/mehmetaktas/ha-vestel-smarthome) temel alır. Kaynak atıfları ve görsellerin koşulları [NOTICE.md](NOTICE.md) belgesindedir. Kurulum paketi iki projenin MIT bildirimlerini de içerir.
