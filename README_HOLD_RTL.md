# PX4 SITL – HOLD ve RTL Uçuş Modları

## 1. Proje Hakkında

Bu çalışma kapsamında PX4 Autopilot kullanılarak sabit kanatlı İHA simülasyonu oluşturulmuş, Gazebo üzerinden uçuş ortamı hazırlanmış ve QGroundControl ile bağlantı sağlanmıştır.

Çalışmanın temel amacı, MAVLink protokolü üzerinden PX4 ile haberleşmek ve HOLD ile RTL uçuş modlarını incelemektir.

## 2. Kullanılan Teknolojiler

- Ubuntu 22.04 LTS
- PX4 Autopilot
- Gazebo Sim 8.15.0
- QGroundControl
- MAVLink
- Python 3
- Pymavlink

## 3. QGroundControl Bağlantısı

QGroundControl açılarak PX4 SITL bağlantısı kontrol edildi. Uçuş planlaması yapıldı.

Planlama ekranında:
- Kalkış noktası (Takeoff)
- Ara noktalar (Waypoints)
- İniş planı (Landing Pattern)

üzerinde çalışıldı.

## 4. MAVLink Haberleşmesi

Python ortamına Pymavlink kütüphanesi kuruldu:

```bash
python3 -m pip install pymavlink
```

PX4 ile UDP üzerinden bağlantı kuruldu:

```python
from pymavlink import mavutil

master = mavutil.mavlink_connection('udpin:0.0.0.0:14540')

master.wait_heartbeat()

print("PX4 bağlantısı başarılı!")
```

Heartbeat mesajı alınarak PX4 ile MAVLink haberleşmesi doğrulandı.

## 5. HOLD Uçuş Modu

HOLD modu, hava aracının mevcut konumunu ve irtifasını korumaya yönelik bekleme modudur.

Bu modda:
- Hava aracı bulunduğu bölgede bekleme davranışı gösterir.
- Uçuş kontrol sistemi konum ve irtifa kontrolünü sürdürür.
- Görev uçuşundan bağımsız olarak bekleme davranışı incelenebilir.

## 6. RTL Uçuş Modu

RTL (Return to Launch), hava aracının kalkış noktasına geri dönmesini sağlayan uçuş modudur.

Bu modda:
- PX4, tanımlı dönüş noktasını kullanır.
- Hava aracı dönüş rotasını takip eder.
- RTL davranışı, uçuş kontrolcüsünün parametrelerine bağlıdır.

## 7. Ön Uçuş Kontrolleri

PX4 komut satırında aşağıdaki kontrol çalıştırıldı:

```bash
commander check
```
