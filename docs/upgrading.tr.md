# Güncelleme ve geçiş

[Ana sayfa](../README.tr.md) · [English](upgrading.md)

## Marketplace üzerinden güncelleme

1. Home Assistant yedeği alın.
2. Marketplace'ten **Vestel Smart Life** güncellemesini yükleyin.
3. Home Assistant'ı yeniden başlatın.

Mevcut entegrasyon kaydını koruyun. Varlık kimlikleri, benzersiz kimlikler ve özel entegrasyon adları korunur. Cihazları kaldırmak veya Vestel uygulamasında yeniden eşleştirmek gerekmez.

**0.4.0**, cihaz desteğini genişletir; 0.3.0 ile gelen durum anahtarlarını değiştirmez.

## 0.3.0 öncesinden yükseltme

0.3.0 sürümünde seçim seçenekleri, enum sensör durumları ve fan modları sabit anahtarlara geçirildi. Ekrandaki etiketleri Home Assistant çevirmeye devam eder.

| Önceki düz metin değeri | Anahtar |
| --- | --- |
| Ekonomi | eco |
| Pamuklu | cotton |
| Soğutma, enum seçeneği veya sensöründe | cooling |
| Auto, klima fan modunda | auto |

Bu değerleri karşılaştıran otomasyon, betik ve şablonları gözden geçirin. Çevrilmiş ekran etiketleri yerine Home Assistant'ın durum araçlarındaki gerçek değerleri kullanın. Gelişmiş apply işlemi üreticinin tam sayı değerlerini kullanmaya devam eder.

Ayrıntılar [0.3.0 sürüm notlarındadır](releases/0.3.0.md).

## Depo ve entegrasyon adları

Depo **halilyildiz/vestel-smart-life-home-assistant**, entegrasyon **Vestel Smart Life** adını kullanır. Dahili alan adı vestel_appliances olarak kalır.

Eski varsayılan kayıt adları otomatik güncellenir; kullanıcının verdiği özel adlar korunur. Yalnızca görünen adı veya depo kaynağını değiştirmek için yapılandırma kaydını silmeyin.

## Başka bir Vestel entegrasyonundan geçiş

Mehmet Aktaş'ın orijinal entegrasyonu vestel_smarthome alanını kullanır. Yapılandırması ve varlık kimlikleri ayrıdır.

Vestel Smart Life'ı kurup aynı evi seçin. Panoları ve otomasyonları yeni varlıklara göre güncelleyin. Geçiş sırasında aynı işi yapan otomasyonları devre dışı bırakın. Yeni kurulumu kontrol ettikten sonra eski kaydı kaldırın.

## Elle kurulum

Sürümdeki custom_components/vestel_appliances klasörünü LICENSE ve NOTICE.md dahil Home Assistant yapılandırma dizininize kopyalayın. Yeniden başlatıp **Ayarlar → Cihazlar ve hizmetler** bölümünden **Vestel Smart Life** ekleyin.

Elle güncellemede Home Assistant yapılandırmasını koruyarak entegrasyon klasörünü değiştirin. Geri dönmek gerekirse önceki paketi ve gerektiğinde ona uygun yedeği geri yükleyin.
