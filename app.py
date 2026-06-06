import psutil
import time

print("Network Traffic Monitor Started...\n")

old = psutil.net_io_counters()

while True:
    time.sleep(1)

    new = psutil.net_io_counters()

    upload_speed = (new.bytes_sent - old.bytes_sent) / 1024
    download_speed = (new.bytes_recv - old.bytes_recv) / 1024

    total_sent = new.bytes_sent / (1024 * 1024)
    total_received = new.bytes_recv / (1024 * 1024)

    print(f"Upload Speed: {upload_speed:.2f} KB/s")
    print(f"Download Speed: {download_speed:.2f} KB/s")
    print(f"Total Sent: {total_sent:.2f} MB")
    print(f"Total Received: {total_received:.2f} MB")
    print("-" * 40)

    old = new