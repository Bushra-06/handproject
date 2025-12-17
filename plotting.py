import serial
import matplotlib.pyplot as plt
from collections import deque
import csv
from datetime import datetime

# -------------------------
# CONFIGURATION
# -------------------------
COM_PORT = "COM10"       # Change to your COM port
BAUD_RATE = 115200       # USB CDC ignores baud but required by pyserial
CSV_FILE = "sensor_log.csv"
WINDOW = 200             # Number of points in live plot
# -------------------------

# Serial connection
ser = serial.Serial(COM_PORT, BAUD_RATE)

# Buffer for live plot
data = deque([0] * WINDOW)

# Create/open CSV file and write header if new
with open(CSV_FILE, mode="w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Timestamp", "SensorValue"])

plt.ion()
fig, ax = plt.subplots()

print("Logging started... Press CTRL+C to stop.")

try:
    while True:
        line = ser.readline().decode(errors='ignore').strip()

        # Validate numeric data
        if line.isdigit():
            value = int(line)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")

            # -------------------------
            # Save to CSV
            # -------------------------
            with open(CSV_FILE, mode="a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([timestamp, value])

            # -------------------------
            # Update Plot
            # -------------------------
            data.append(value)
            data.popleft()

            ax.clear()
            ax.plot(data)
            ax.set_ylim(0, 1024)
            ax.set_title("Real-Time Sensor Data")
            ax.set_xlabel("Samples")
            ax.set_ylabel("Sensor Value")
            plt.pause(0.001)

except KeyboardInterrupt:
    print("\nLogging stopped.")
    ser.close()
