import threading
from flask import Flask, render_template
from flask_socketio import SocketIO
import serial
import serial.tools.list_ports
import time

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

ser = None

def find_arduino_port():
    """Auto-detect Arduino port on any OS"""
    ports = serial.tools.list_ports.comports()
    keywords = ['arduino', 'usbmodem', 'usbserial', 'ch340', 'cp210', 'acm', 'usb']
    for port in ports:
        desc = (port.description + port.manufacturer if port.manufacturer else port.description).lower()
        if any(k in desc for k in keywords):
            print(f"Arduino found: {port.device} — {port.description}")
            return port.device
    # fallback: return first available port
    if ports:
        print(f"No Arduino detected, trying first available port: {ports[0].device}")
        return ports[0].device
    return None

def get_serial():
    global ser
    if ser is None or not ser.is_open:
        port = find_arduino_port()
        if port is None:
            print("No serial ports found. Is the Arduino connected?")
            return None
        try:
            ser = serial.Serial(port, 9600, timeout=1)
            print(f"Connected to {port}")
        except serial.SerialException as e:
            print(f"Could not open port {port}: {e}")
            return None
    return ser

def read_arduino():
    while True:
        port = get_serial()
        if port is None:
            time.sleep(2)
            continue
        try:
            line = port.readline().decode('utf-8', errors='replace').strip()
            if line:
                socketio.emit('data', line)
        except serial.SerialException as e:
            print(f"Serial error: {e}")
            ser = None
            time.sleep(1)
        except Exception as e:
            print(f"Unexpected error: {e}")
        time.sleep(0.1)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    t = threading.Thread(target=read_arduino, daemon=True)
    t.start()
    socketio.run(app, host='0.0.0.0', port=5000)
