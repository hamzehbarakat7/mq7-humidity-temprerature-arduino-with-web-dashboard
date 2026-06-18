# MQ7 + Humidity + Temperature Arduino Web Dashboard

Real-time web dashboard for Arduino sensors (MQ7 gas, temperature, humidity) using Flask + SocketIO.

## Features
- Auto-detects Arduino port on **any OS** (Windows, macOS, Linux) — no manual config needed
- Live data streaming via WebSocket
- Reconnects automatically if Arduino disconnects

## Requirements
- Python 3.7+
- Arduino connected via USB

## Setup

**1. Install dependencies**
```bash
pip install flask flask-socketio pyserial
```

**2. Run**
```bash
python app.py
```

**3. Open browser**
```
http://localhost:5000
```

That's it — the app will auto-detect your Arduino port.

## Arduino Serial Format
The Arduino should send comma-separated values over Serial at 9600 baud:
```
25.3,60.1,420
```
`temperature,humidity,gas`

## Troubleshooting

| Problem | Fix |
|---|---|
| Arduino not detected | Make sure it's plugged in before running the app |
| Linux permission error | Run: `sudo usermod -a -G dialout $USER` then re-login |
| Wrong data | Check your Arduino sketch sends `temp,hum,gas` format at 9600 baud |

## Project Structure
```
robtex-dashboard/
├── app.py              # Flask backend + auto port detection
├── run.sh              # Quick start script (Linux/macOS)
├── templates/
│   └── index.html      # Dashboard UI
└── static/
    ├── style.css
    └── script.js
```
