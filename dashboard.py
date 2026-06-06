import tkinter as tk
import psutil
import socket
import sqlite3

root = tk.Tk()
root.title("Network Traffic Monitor")
root.geometry("600x550")
root.configure(bg="#1e1e1e")

monitoring = True

# ---------------- Labels ----------------

upload_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)
upload_label.pack(pady=10)

download_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)
download_label.pack(pady=10)

sent_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)
sent_label.pack(pady=10)

received_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="white"
)
received_label.pack(pady=10)

ip_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="lightgreen"
)
ip_label.pack(pady=10)

status_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="lightgreen"
)
status_label.pack(pady=10)

log_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#1e1e1e",
    fg="yellow"
)
log_label.pack(pady=10)

# ---------------- Buttons ----------------

def start_monitoring():
    global monitoring
    monitoring = True
    status_label.config(text="Status: Monitoring")

def stop_monitoring():
    global monitoring
    monitoring = False
    status_label.config(text="Status: Paused")

start_btn = tk.Button(
    root,
    text="Start Monitoring",
    command=start_monitoring,
    bg="green",
    fg="white",
    width=20
)
start_btn.pack(pady=5)

stop_btn = tk.Button(
    root,
    text="Stop Monitoring",
    command=stop_monitoring,
    bg="red",
    fg="white",
    width=20
)
stop_btn.pack(pady=5)

# ---------------- Monitoring ----------------

old = psutil.net_io_counters()

def update_stats():
    global old

    if monitoring:

        new = psutil.net_io_counters()

        upload = (new.bytes_sent - old.bytes_sent) / 1024
        download = (new.bytes_recv - old.bytes_recv) / 1024

        total_sent = new.bytes_sent / (1024 * 1024)
        total_received = new.bytes_recv / (1024 * 1024)

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip_address = s.getsockname()[0]
            s.close()

            network_status = "Connected"

        except:
            ip_address = "Not Available"
            network_status = "Disconnected"

        upload_label.config(
            text=f"Upload: {upload:.2f} KB/s"
        )

        download_label.config(
            text=f"Download: {download:.2f} KB/s"
        )

        sent_label.config(
            text=f"Total Sent: {total_sent:.2f} MB"
        )

        received_label.config(
            text=f"Total Received: {total_received:.2f} MB"
        )

        ip_label.config(
            text=f"IP Address: {ip_address}"
        )

        status_label.config(
            text=f"Status: {network_status}"
        )

        # Count Logs Stored
        try:
            conn = sqlite3.connect("logs.db")
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COUNT(*) FROM traffic"
            )

            count = cursor.fetchone()[0]

            log_label.config(
                text=f"Logs Stored: {count}"
            )

            conn.close()

        except:
            log_label.config(
                text="Logs Stored: N/A"
            )

        old = new

    root.after(1000, update_stats)

update_stats()

root.mainloop()