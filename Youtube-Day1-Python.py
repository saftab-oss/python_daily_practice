import psutil
import time

# Set your warning thresholds (%)
CPU_THRESHOLD = 80.0
MEM_THRESHOLD = 80.0
DISK_THRESHOLD = 85.0

print("Starting system monitor... Press Ctrl+C to stop.\n")

try:
    while True:
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        print(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

        # Threshold alerts
        if cpu > CPU_THRESHOLD:
            print(f"⚠️ WARNING: High CPU usage ({cpu}%)!")
        if memory > MEM_THRESHOLD:
            print(f"⚠️ WARNING: High Memory usage ({memory}%)!")
        if disk > DISK_THRESHOLD:
            print(f"⚠️ WARNING: Low Disk space ({disk}% used)!")

        # Wait 2 seconds before the next check
        time.sleep(2)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")
