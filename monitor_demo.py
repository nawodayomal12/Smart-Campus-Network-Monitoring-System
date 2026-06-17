


### monitor_demo.py එකේ තියෙන්න ඕනේ මේ code එක විතරයි


import socket
from datetime import datetime
import time

devices = {
    "Google": ("google.com", 80),
    "Cloudflare": ("cloudflare.com", 80),
    "GitHub": ("github.com", 80)
}

while True:

    print("\n===== NETWORK STATUS =====")

    online = 0
    offline = 0

    for name, (host, port) in devices.items():

        try:
            socket.create_connection((host, port), timeout=3)
            status = "ONLINE"
            online += 1
        except:
            status = "OFFLINE"
            offline += 1

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"{name} ({host}) --> {status}")

        with open("network_log.txt", "a") as f:
            f.write(f"{now} | {name} | {host} | {status}\n")

    print("\n===== SUMMARY =====")
    print(f"Online Devices : {online}")
    print(f"Offline Devices: {offline}")

    time.sleep(30)