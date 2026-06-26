# Smart Home IoT Monitoring System

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![MQTT](https://img.shields.io/badge/MQTT-HiveMQ%20Cloud-005B94)
![Frontend](https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-E34F26)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

Production-style software-only Smart Home IoT platform with simulated sensors, MQTT telemetry over HiveMQ Cloud, Flask REST APIs, and a responsive dashboard.

Repository: [Balasubramanian9789/SmartHome-IoT-Monitoring-System](https://github.com/Balasubramanian9789/SmartHome-IoT-Monitoring-System)

## Project Overview

This project simulates a smart home environment and demonstrates the complete IoT software pipeline:

- Sensor/state simulation in Python
- MQTT publish/subscribe via HiveMQ Cloud
- Real-time backend ingestion in Flask
- REST API exposure for clients and integrations
- Responsive web dashboard with live cards, status pills, controls, and trend chart
- Cloud deployment split: Render (backend) + Netlify (frontend)

## Key Features

- Simulated telemetry: temperature, humidity, fan, light, door, motion
- MQTT command channel for device control
- Thread-safe latest-state and history buffer
- REST endpoints for health, latest values, history, topics, control, MQTT status
- Responsive dashboard for desktop/mobile
- Deployment-ready configuration files for Render and Netlify

## Tech Stack

- Backend: Python, Flask, Flask-CORS, Paho MQTT, Gunicorn
- Frontend: HTML, CSS, JavaScript, Chart.js, Font Awesome
- Cloud: HiveMQ Cloud, Render, Netlify
- DevOps: GitHub, environment-variable based configuration

## Folder Structure

```text
SmartHome-IoT/
  backend/
    app.py
    mqtt_client.py
    sensor_sim.py
    requirements.txt
    Procfile
  frontend/
    index.html
    style.css
    script.js
  docs/
    explanation.md
    installation.md
    deployment.md
    api.md
    demo_video_script.md
    architecture.mmd
    mqtt-communication.mmd
    workflow.mmd
    architecture.png
    architecture.png.prompt.md
  screenshots/
    dashboard-placeholder.svg
    github-repository-placeholder.svg
    hivemq-cloud-placeholder.svg
    render-deployment-placeholder.svg
    netlify-deployment-placeholder.svg
    rest-api-response-placeholder.svg
    mqtt-message-flow-placeholder.svg
    image_generation_prompts.md
  .env.example
  .gitignore
  LICENSE
  netlify.toml
  render.yaml
  README.md
```

## Quick Start

1. Backend setup

```bash
cd backend
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Configure environment

- Copy `.env.example` to `.env`
- Fill in your HiveMQ Cloud host, username, and password

3. Run backend API

```bash
cd backend
python app.py
```

4. Run simulator (second terminal)

```bash
cd backend
python sensor_sim.py
```

5. Open frontend

- Open `frontend/index.html` directly, or
- Visit backend-served UI at `http://localhost:5000`
- If hosted separately (Netlify), set API Base URL in dashboard header

## MQTT Topics

- Published by simulator:
  - `smarthome/sensors/temperature`
  - `smarthome/sensors/humidity`
  - `smarthome/status/fan`
  - `smarthome/status/light`
  - `smarthome/status/door`
  - `smarthome/status/motion`
- Published by backend controls:
  - `smarthome/commands/fan`
  - `smarthome/commands/light`
  - `smarthome/commands/door`

## REST API

See detailed API docs in `docs/api.md`.

Core endpoints:

- `GET /api/health`
- `GET /api/latest`
- `GET /api/history?limit=60`
- `GET /api/topics`
- `GET /api/mqtt-status`
- `POST /api/control`

## Architecture and Workflow

- Full explanation and Mermaid diagrams: `docs/explanation.md`
- Standalone Mermaid sources:
  - `docs/architecture.mmd`
  - `docs/mqtt-communication.mmd`
  - `docs/workflow.mmd`

## Deployment

- Render backend guide: `docs/deployment.md`
- Netlify frontend guide: `docs/deployment.md`
- Config files:
  - `render.yaml`
  - `backend/Procfile`
  - `netlify.toml`

## Screenshots

Placeholder portfolio screenshots and generation prompts are provided in `screenshots/`.

## Suggested Commit Messages

- `feat(backend): add resilient Flask-MQTT bridge with history and control APIs`
- `feat(simulator): support command subscriptions and realistic telemetry publishing`
- `feat(frontend): build responsive real-time dashboard with chart and device controls`
- `docs: add architecture, API, deployment, and demo script documentation`
- `chore: add render/netlify configs, env template, gitignore, and license`

## GitHub Repository Description

Software-only Smart Home IoT Monitoring System using Python, Flask, MQTT (HiveMQ Cloud), REST APIs, and a responsive JavaScript dashboard, deployed with Render and Netlify.

## Future Improvements

- WebSocket streaming endpoint for lower-latency UI updates
- AuthN/AuthZ for control API
- Persistent time-series storage (InfluxDB or PostgreSQL)
- CI pipeline for linting and deployment checks
- Enhanced anomaly detection for sensor trends

## License

Distributed under the MIT License. See `LICENSE`.
