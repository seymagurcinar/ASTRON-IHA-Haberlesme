# MAVLink ile PX4 Uçuş Modu Kontrolü

## 1. Amaç

Bu çalışmanın amacı, PX4 Autopilot ile Python arasında MAVLink haberleşmesi kurmak ve uçuş modlarının harici bir uygulama üzerinden nasıl kontrol edildiğini incelemektir.

Çalışmada özellikle HOLD ve RTL modlarının kontrolüne, mod geçişlerinin izlenmesine ve HEARTBEAT mesajlarının incelenmesine odaklanılmaktadır.

## 2. MAVLink Nedir?

MAVLink, insansız hava araçları ile yer kontrol istasyonları ve harici kontrol uygulamaları arasında iletişim kurmak için kullanılan hafif bir haberleşme protokolüdür.

Bu projede MAVLink, Python uygulaması ile PX4 arasındaki iletişimi sağlamak için kullanılmaktadır.

## 3. Pymavlink Kütüphanesi

Python üzerinden MAVLink mesajları göndermek ve almak amacıyla Pymavlink kullanılmıştır.

Kurulum:

```bash
python3 -m pip install pymavlink
```

## 4. PX4 Bağlantısı

PX4 ile UDP üzerinden bağlantı kurulmuştur.

Kullanılan bağlantı adresi:

```text
udpin:0.0.0.0:14540
```

Bağlantı kodu:

```python
from pymavlink import mavutil

master = mavutil.mavlink_connection(
    'udpin:0.0.0.0:14540'
)

master.wait_heartbeat(timeout=30)

print("PX4 bağlantısı başarılı!")
```

`wait_heartbeat()` fonksiyonu, PX4 sisteminden HEARTBEAT mesajı alınmasını bekler. Bu mesaj, bağlantının kurulduğunu ve sistemin tanımlanabildiğini doğrulamak için kullanılır.

## 5. Uçuş Modu Komutları

Projede uçuş modu seçimi için Python üzerinden PX4'e MAVLink mod değiştirme mesajı gönderilmektedir.

Kullanılan kodda PX4 özel mod değerleri şu şekilde tanımlanmıştır:

| Uçuş Modu | Main Mode | Sub Mode |
|---|---:|---:|
| HOLD | 4 | 3 |
| MISSION | 4 | 4 |
| RTL | 4 | 5 |

Bu değerler uygulamadaki PX4 özel mod kodlamasını temsil eder.

## 6. Mod Değişiminin Doğrulanması

Mod değiştirme komutu gönderildikten sonra HEARTBEAT mesajları dinlenir.

Gelen mesajdaki `custom_mode` alanı incelenerek aktif modun istenen mod olup olmadığı kontrol edilir.

Mod değişimi doğrulanamazsa kullanıcıya QGroundControl üzerinden kontrol etmesi gerektiği bildirilir.

## 7. Python Uygulaması

Uçuş modu kontrol kodu aşağıdaki dosyada bulunmaktadır:

```text
scripts/flight_modes.py
```

Uygulama menüsünde:

- 1: HOLD
- 2: MISSION
- 3: RTL
- 4: Çıkış

seçenekleri sunulmaktadır.

## 8. Test ve Doğrulama

MAVLink bağlantısı sırasında PX4 sisteminden HEARTBEAT mesajı alınmıştır.
