# Installation Guide

## Prerequisites

- Python 3.10+
- HiveMQ Cloud cluster and credentials
- Git

## 1. Clone Repository

```bash
git clone https://github.com/Balasubramanian9789/SmartHome-IoT-Monitoring-System.git
cd SmartHome-IoT
```

## 2. Configure Environment

Create `.env` in repository root (or backend folder) from `.env.example`:

```env
MQTT_HOST=<your-cluster>.s1.eu.hivemq.cloud
MQTT_PORT=8883
MQTT_USERNAME=<your-username>
MQTT_PASSWORD=<your-password>
MQTT_CLIENT_ID=smarthome-backend
MQTT_TOPIC_ROOT=smarthome
PORT=5000
START_MQTT_ON_BOOT=true
SIM_INTERVAL=2.0
```

## 3. Install Backend Dependencies

```bash
cd backend
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 4. Start Backend

```bash
cd backend
python app.py
```

Expected health response:

- `GET http://localhost:5000/api/health`
- Returns JSON with status `ok`

## 5. Start Simulator

Use a second terminal:

```bash
cd backend
python sensor_sim.py
```

## 6. Open Frontend Dashboard

- Option A: `http://localhost:5000` (served by Flask)
- Option B: open `frontend/index.html` and set API Base URL to your backend

## Troubleshooting

- If MQTT is not connected, check credentials and firewall/TLS settings.
- If dashboard shows no data, ensure simulator is running and MQTT topic root matches.
- If `/api/control` works but states do not persist, verify simulator command subscription logs.
