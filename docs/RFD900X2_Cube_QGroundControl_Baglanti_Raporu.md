# RFD900X2 – Cube ve QGroundControl Bağlantı Çalışması

## 1. Çalışmanın Amacı

Bu çalışmada RFD900X2 telemetri modemlerinin bilgisayar ve Cube uçuş kontrolcüsü ile bağlantısı hazırlandı. Radyo modülünün seri port üzerinden erişilebilirliği kontrol edildi ve QGroundControl üzerinden araç bağlantısının doğrulanması hedeflendi.

## 2. Kullanılan Donanım ve Yazılımlar

- Ubuntu 22.04
- Cube uçuş kontrolcüsü
- 2 adet RFD900X2 telemetri modülü (yer ve hava tarafı)
- USB bağlantısı
- PX4
- QGroundControl
- `picocom`

## 3. Yapılan İşlemler

### 3.1. RFD900X2 Modülünün Bilgisayara Bağlanması

Yer tarafındaki RFD900X2 modülü USB üzerinden bilgisayara bağlandı. Linux üzerinde seri portun `/dev/ttyUSB0` olarak göründüğü kontrol edildi.

```bash
ls -l /dev/ttyUSB*
lsusb
```
`/dev/ttyUSB0` cihaz adı işleme başlamadan önce port yeniden kontrol edilmelidir.

### 3.2. Picocom ile Seri Bağlantının Kontrol Edilmesi

Modüle 57600 baud hızında bağlanmak için şu komut kullanıldı:

```bash
picocom -b 57600 /dev/ttyUSB0
```

Modülün AT komutlarına cevap verdiği ve aşağıdaki kimlik bilgisini verdiği görüldü:

```text
RFD SiK 3.57 on RFD900X2
```

Kalibrasyon kontrolünde şu çıktı alındı:

```text
CAL Valid
```

Bu çıktı, modülün kalibrasyon durumunun geçerli olduğunu gösterir.

Picocom'dan çıkmak için `Ctrl+A`, ardından `Ctrl+X` kullanılır.

### 3.3. Cube Bağlantısının Hazırlanması

İkinci RFD900X2 modülü Cube uçuş kontrolcüsüne bağlandı. Böylece yer tarafındaki radyo bilgisayara, hava tarafındaki radyo ise Cube'e bağlanacak şekilde bağlantı düzeni oluşturuldu.

Radyo üzerindeki LED göstergesi gözlemlendi. LED'in yanıp sönmesi tek başına iki radyo arasında MAVLink bağlantısının kurulduğunu kanıtlamaz; bağlantı ayrıca QGroundControl üzerinden doğrulanmalıdır.

### 3.4. PX4 MAVLink Durumunun İncelenmesi

PX4 terminalinde `mavlink status` komutuyla MAVLink bağlantı durumu incelendi. Ekranda radyo bağlantısına ait seri taşıma bilgisi şu şekilde görüntülendi:

```text
transport protocol: serial (/dev/ttyUSB0 @57600)
```

Ayrıca alınan mesaj sayısının görüntülendiği bir bağlantı örneği görüldü:

```text
Received Messages:
sysid: 51, compid: 68, Total: 14 (lost: 0)
```

Bu çıktı, ilgili MAVLink bağlantısı üzerinden o anda mesaj alındığını gösterir.

### 3.5. QGroundControl Üzerinden Kontrol

QGroundControl açılarak araç bağlantısının otomatik algılanıp algılanmadığı kontrol edilmeye başlandı.

QGroundControl, desteklenen cihazları USB/seri port üzerinden otomatik algılayıp bağlanabilir. Bu nedenle yer tarafındaki RFD900X2 bilgisayara USB ile takıldığında, QGC'nin SiK Radio otomatik bağlantı özelliği etkinse ayrıca elle port seçmek veya bağlantı oluşturmak gerekmeyebilir.

QGC belgelerinde otomatik bağlantı destekleri arasında USB üzerinden Pixhawk ve seri/USB üzerinden SiK Radio bağlantısı yer alır. SiK Radio otomatik bağlantı seçeneği varsayılan olarak etkin olabilir; yine de kullanılan QGC sürümünde ayarı kontrol etmek gerekir.

QGroundControl'ün yalnızca açılması, radyo bağlantısının başarılı olduğunu göstermez. Bağlantı, araç verilerinin gerçekten alınmasıyla doğrulanmalıdır.

## 4. Kullanılan Komutlar

| Amaç | Komut |
|---|---|
| USB cihazlarını listeleme | `lsusb` |
| USB seri portlarını listeleme | `ls -l /dev/ttyUSB*` |
| RFD900X2 seri bağlantısını açma | `picocom -b 57600 /dev/ttyUSB0` |
| PX4 MAVLink durumunu görüntüleme | `mavlink status` |
| MAVLink seri bağlantısını başlatma | `mavlink start -d /dev/ttyUSB0 -b 57600 -m onboard` |

## 5. Gözlemlenen Sonuçlar

- RFD900X2 modülü bilgisayarda `/dev/ttyUSB0` seri portu üzerinden görüldü.
- Picocom üzerinden modüle erişildi.
- Modül kimliği `RFD SiK 3.57 on RFD900X2` olarak görüntülendi.
- `CAL Valid` çıktısı alındı.
- PX4 MAVLink durum ekranında radyo bağlantısına ait seri taşıma bilgisi ve alınan mesaj sayısı görüntülendi.
- İkinci RFD900X2 modülü Cube tarafına bağlandı.
- Son aşamada QGroundControl üzerinden araç bağlantısının kontrol edilmesine geçildi.

## 7. Sonuç

RFD900X2 telemetri modülüne USB-seri bağlantı üzerinden erişildi; modül bilgisi ve kalibrasyon durumu kontrol edildi. Cube tarafındaki ikinci radyo modülü bağlandı ve PX4 MAVLink durum bilgileri incelendi. Son aşamada QGroundControl üzerinden araç heartbeat ve telemetri verilerinin doğrulanması hedeflendi.

