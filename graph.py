import psutil
import sqlite3
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Database connection
conn = sqlite3.connect("logs.db")
cursor = conn.cursor()

upload_data = []
download_data = []

old = psutil.net_io_counters()

def update(frame):
    global old

    new = psutil.net_io_counters()

    upload = (new.bytes_sent - old.bytes_sent) / 1024
    download = (new.bytes_recv - old.bytes_recv) / 1024

    # Save to database
    cursor.execute(
        "INSERT INTO traffic (upload, download) VALUES (?, ?)",
        (upload, download)
    )
    conn.commit()

    upload_data.append(upload)
    download_data.append(download)

    if len(upload_data) > 20:
        upload_data.pop(0)
        download_data.pop(0)

    plt.cla()

    plt.plot(upload_data, label="Upload KB/s")
    plt.plot(download_data, label="Download KB/s")

    plt.title("Network Traffic Monitor")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Speed (KB/s)")
    plt.grid(True)
    plt.legend()

    old = new

fig = plt.figure(figsize=(10, 5))
ani = FuncAnimation(fig, update, interval=1000)

plt.tight_layout()
plt.show()

conn.close()