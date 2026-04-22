import random
import time

packets_data = []

def start_sniffing():
    protocols = ["TCP", "UDP", "ICMP"]

    while True:
        packet = {
            "time": time.strftime("%H:%M:%S"),
            "src": f"192.168.1.{random.randint(1,255)}",
            "dst": f"10.0.0.{random.randint(1,255)}",
            "protocol": random.choice(protocols),
            "alert": random.choice(["Normal", "⚠️ Possible Scan"])
        }

        packets_data.append(packet)
        time.sleep(1)