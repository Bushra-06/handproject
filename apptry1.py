from flask import Flask, Response, render_template
import serial
import time
import json

app = Flask(__name__)

# Open serial port
ser = serial.Serial("COM10", 115200, timeout=1)

@app.route('/')
def index():
    return render_template("indextry.html")

def stream_data():
    while True:
        if ser.in_waiting:
            line = ser.readline().decode(errors="ignore").strip()
            print("SENDING:", line)  # Debug print

            if line != "":
                try:
                    # Expected format:
                    # C0=1057  C1=1051  C2=1049  C3=766

                    parts = line.replace("=", " ").split()

                    data = {
                        "C0": float(parts[1]),
                        "C1": float(parts[3]),
                        "C2": float(parts[5]),
                        "C3": float(parts[7])
                    }

                    yield f"data:{json.dumps(data)}\n\n"

                except:
                    pass

        time.sleep(0.05)

@app.route('/data')
def data():
    return Response(stream_data(), mimetype='text/event-stream')

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
