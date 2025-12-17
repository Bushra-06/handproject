from flask import Flask, Response, render_template
import serial
import time

app = Flask(__name__)

# Open serial port
ser = serial.Serial("COM10", 115200, timeout=1)

@app.route('/')
def index():
    return render_template("index.html")

def stream_data():
    while True:
        if ser.in_waiting:
            line = ser.readline().decode(errors="ignore").strip()
            print("SENDING:", line)  # Debug print

            if line != "":
                try:
                    value = float(line)   # Your values are already numeric
                    yield f"data:{value}\n\n"
                except:
                    pass

        time.sleep(0.05)

@app.route('/data')
def data():
    return Response(stream_data(), mimetype='text/event-stream')

if __name__ == "__main__":
        app.run(debug=False, use_reloader=False)