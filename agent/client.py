

import requests
import psutil
import socket
import platform
import time

from datetime import datetime, timezone


# ==========================================
# NETPULSE CLIENT AGENT
# ==========================================

SERVER_URL = "http://127.0.0.1:8000/api/telemetry"

DEVICE_ID = "win-lab-01"

REFRESH_INTERVAL = 2


# ==========================================
# NETWORK COUNTERS INITIALIZATION
# ==========================================

previous_net = psutil.net_io_counters()
previous_time = time.monotonic()


# ==========================================
# COLLECT SYSTEM METRICS
# ==========================================

def collect_metrics():

    global previous_net, previous_time

    # CPU usage
    cpu = psutil.cpu_percent(interval=1)

    # RAM usage
    ram = psutil.virtual_memory().percent

    # Network counters
    current_net = psutil.net_io_counters()
    current_time = time.monotonic()

    elapsed = current_time - previous_time

    # Calculate network speed in KB/s
    upload = (
        current_net.bytes_sent - previous_net.bytes_sent
    ) / 1024 / elapsed

    download = (
        current_net.bytes_recv - previous_net.bytes_recv
    ) / 1024 / elapsed

    # Update previous measurements
    previous_net = current_net
    previous_time = current_time

    # Device information
    hostname = socket.gethostname()

    try:
        ip_address = socket.gethostbyname(hostname)
    except socket.gaierror:
        ip_address = "127.0.0.1"

    # Create JSON message
    message = {
        "device_id": DEVICE_ID,
        "device_name": hostname,
        "ip_address": ip_address,
        "os": platform.system() + " " + platform.release(),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "cpu_percent": cpu,
        "ram_percent": ram,
        "net_upload_kbps": round(upload, 2),
        "net_download_kbps": round(download, 2)
    }

    return message


# ==========================================
# SEND DATA TO SERVER
# ==========================================

def send_telemetry():

    data = collect_metrics()

    try:

        response = requests.post(
            SERVER_URL,
            json=data,
            timeout=5
        )

        response.raise_for_status()

        print("\n========== NETPULSE TELEMETRY ==========")

        print("Device:", data["device_name"])
        print("IP Address:", data["ip_address"])

        print("CPU Usage:", data["cpu_percent"], "%")
        print("RAM Usage:", data["ram_percent"], "%")

        print("Network Upload:", data["net_upload_kbps"], "KB/s")
        print("Network Download:", data["net_download_kbps"], "KB/s")

        print("HTTP Status:", response.status_code)

        print("Server Response:", response.json())

        print("========================================")

    except requests.RequestException as error:

        print("\n[ERROR] Communication with server failed:")
        print(error)


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("========================================")
    print("       NETPULSE CLIENT AGENT")
    print("========================================")
    print("Device ID:", DEVICE_ID)
    print("Server:", SERVER_URL)
    print("Refresh interval:", REFRESH_INTERVAL, "seconds")
    print("Agent started successfully.")
    print("Press CTRL+C to stop.")
    print("========================================")

    try:

        while True:

            send_telemetry()

            time.sleep(REFRESH_INTERVAL)

    except KeyboardInterrupt:

        print("\nNetPulse Client Agent stopped.")
