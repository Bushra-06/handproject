import serial

ser = serial.Serial("COM8", 115200, timeout=1)

while True:
    if ser.in_waiting:
        line = ser.readline().decode(errors="ignore").strip()
        print("RAW:", line)
