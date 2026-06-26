# Deployment Guide

## Backend on Render

### Option A: Blueprint (render.yaml)

1. Push repository to GitHub.
2. In Render, choose New + Blueprint.
3. Select this repository.
4. Render reads `render.yaml` and creates service `smarthome-iot-backend`.
5. Set secret env vars in Render dashboard:
   - `MQTT_HOST`
   - `MQTT_USERNAME`
   - `MQTT_PASSWORD`
6. Deploy and verify:
   - `https://<service>.onrender.com/api/health`
   - `https://<service>.onrender.com/api/mqtt-status`

### Option B: Manual Web Service

- Root directory: `backend`
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4`

## Frontend on Netlify

1. Create new site from Git.
2. Build settings:
   - Base directory: `frontend`
   - Publish directory: `frontend`
   - Build command: none required
3. Ensure `netlify.toml` is detected.
4. Open deployed dashboard URL.
5. In dashboard header, set API Base URL to Render backend URL.

## HiveMQ Cloud Setup

1. Create or open your HiveMQ Cloud cluster.
2. Create credentials (username/password).
3. Use TLS port `8883`.
4. Set backend and simulator environment variables accordingly.

## Post-Deployment Validation

- Backend health endpoint returns `status: ok`
- MQTT status endpoint reports `connected: true`
- Simulator logs show periodic publishes
- Dashboard cards and chart update continuously
- Control buttons trigger `/api/control` and reflect status updates
