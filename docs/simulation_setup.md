# HOLD ve RTL Uçuş Modları – Simülasyon Çalışması

## 1. Çalışmanın Amacı

Bu çalışmanın temel amacı, PX4 Autopilot kullanan sabit kanatlı bir İHA'da HOLD ve RTL uçuş modlarının çalışma mantığını öğrenmek, bu modları simülasyon ortamında uygulamak ve uçuş kontrol süreçlerini incelemektir.

Çalışma kapsamında hava aracının uçuş modlarının değiştirilmesi, MAVLink üzerinden komut gönderilmesi, mod geçişlerinin doğrulanması ve hava aracının uçuş davranışlarının gözlemlenmesi hedeflenmektedir.

Özellikle aşağıdaki konulara odaklanılmaktadır:

- HOLD modunun çalışma prensibi ve kullanım amacı
- RTL modunun çalışma prensibi ve kalkış noktasına dönüş süreci
- Uçuş modlarının MAVLink üzerinden kontrol edilmesi
- PX4 ile QGroundControl arasındaki haberleşmenin incelenmesi

## 2. HOLD Uçuş Modu

HOLD, hava aracının mevcut görevini durdurarak bekleme davranışına geçmesini sağlayan uçuş modudur.

Sabit kanatlı hava araçlarında bu mod, aracın belirlenen bekleme davranışını gerçekleştirmesini sağlar.

### İncelenen Konular

- HOLD moduna geçiş
- Uçuş modunun PX4 tarafından algılanması
- Hava aracının bekleme davranışı
- Mod değişiminin QGroundControl üzerinden izlenmesi
- MAVLink HEARTBEAT mesajı üzerinden aktif modun kontrol edilmesi

## 3. RTL Uçuş Modu

RTL (Return to Launch), hava aracının tanımlanmış kalkış noktasına geri dönmesini sağlayan uçuş modudur.

PX4, yapılandırılmış dönüş ve navigasyon parametrelerine göre hava aracının başlangıç konumuna yönelmesini sağlar.

### İncelenen Konular

- RTL modunun etkinleştirilmesi
- Kalkış noktasının dönüş hedefi olarak kullanılması
- Dönüş sürecinde navigasyon davranışının gözlemlenmesi
- QGroundControl üzerinden RTL durumunun izlenmesi

## 4. MAVLink ile Uçuş Modu Kontrolü

Uçuş modlarının Python üzerinden kontrol edilebilmesi için Pymavlink kütüphanesi kullanılmıştır.

PX4 ile UDP üzerinden bağlantı kurulmuş ve HEARTBEAT mesajı alınarak haberleşme doğrulanmıştır.

Kullanılan bağlantı adresi:

```text
udpin:0.0.0.0:14540
```

Uçuş modu kontrolü için hazırlanan Python uygulaması:

```text
scripts/flight_modes.py
```

Uygulama üzerinden aşağıdaki modlar seçilebilir:

| Seçenek | Uçuş Modu |
|---|---|
| 1 | HOLD |
| 2 | MISSION |
| 3 | RTL |
| 4 | Çıkış |


## 5. Gerçekleştirilen Çalışmalar

- PX4 SITL ve Gazebo simülasyonu çalıştırıldı.
- Sabit kanatlı Cessna modeli kullanıldı.
- QGroundControl bağlantısı kuruldu ve doğrulandı.
- Simülasyon başlangıç konumu tanımlandı.
- Görev planlama ve iniş planı arayüzleri incelendi.
- Pymavlink ile PX4 bağlantısı kuruldu.
- MAVLink HEARTBEAT mesajı alındı.
- HOLD, MISSION ve RTL modlarını seçmek için Python uygulaması hazırlandı.
- Uçuş öncesi kontrol ve durum verileri incelendi.

---

**ASTRON – Sabit Kanatlı İHA Haberleşme ve Uçuş Kontrol Çalışmaları**
