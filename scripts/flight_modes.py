from pymavlink import mavutil
import time

master = mavutil.mavlink_connection(
    'udpin:0.0.0.0:14540'
)

print("PX4 bağlantısı bekleniyor...")
master.wait_heartbeat(timeout=30)

print("PX4 bağlantısı başarılı!")

def set_mode(main_mode, sub_mode, mode_name):

    custom_mode = (main_mode << 16) | (sub_mode << 24)

    master.mav.set_mode_send(
        master.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        custom_mode
    )

    print(f"{mode_name} komutu gönderildi.")

    deadline = time.time() + 5

    while time.time() < deadline:
        msg = master.recv_match(
            type="HEARTBEAT",
            blocking=True,
            timeout=1
        )

        if msg and msg.get_srcSystem() == master.target_system:
            current_main = (msg.custom_mode >> 16) & 0xFF
            current_sub = (msg.custom_mode >> 24) & 0xFF

            if (current_main, current_sub) == (main_mode, sub_mode):
                print(f"{mode_name} modu doğrulandı!")
                return

    print("Mod değişimi doğrulanamadı. QGroundControl'den kontrol et.")

while True:

    print("\n--- PX4 FLIGHT MODES ---")
    print("1 - HOLD")
    print("2 - MISSION")
    print("3 - RTL")
    print("4 - ÇIKIŞ")

    secim = input("Seçimin: ")

    if secim == "1":
        set_mode(4, 3, "HOLD")

    elif secim == "2":
        set_mode(4, 4, "MISSION")

    elif secim == "3":
        set_mode(4, 5, "RTL")

    elif secim == "4":
        break
