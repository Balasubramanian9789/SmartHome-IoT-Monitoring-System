# System Explanation

## Architecture Summary

The Smart Home IoT Monitoring System is a software-only, cloud-connected IoT pipeline designed to demonstrate embedded-software-style architecture without physical hardware.

- `sensor_sim.py` emulates smart-home telemetry and controllable devices.
- HiveMQ Cloud is the secure MQTT message broker over TLS.
- `mqtt_client.py` subscribes to MQTT topics and updates centralized state.
- `app.py` exposes REST endpoints and forwards commands to MQTT.
- Frontend dashboard fetches live state and visualizes trends with Chart.js.

## Architecture Diagram (Mermaid)

```mermaid
flowchart LR
    subgraph SensorLayer[Sensor Simulation Layer]
        SIM[sensor_sim.py]
    end

    subgraph Messaging[MQTT Broker]
        HMQ[HiveMQ Cloud]
    end

    subgraph Backend[Backend Service]
        BR[mqtt_client.py]
        API[Flask app.py REST API]
        ST[(In-memory SmartHomeState)]
        BR --> ST
        API --> ST
    end

    subgraph Frontend[Presentation Layer]
        UI[index.html + script.js + style.css]
        CH[Chart.js Trend View]
    end

    SIM -->|publish sensors/status| HMQ
    API -->|publish commands| HMQ
    HMQ -->|subscribe sensors/status| BR
    UI -->|GET/POST /api/*| API
    UI --> CH
```

## MQTT Communication Diagram (Mermaid)

```mermaid
sequenceDiagram
    participant Sim as Sensor Simulator
    participant Broker as HiveMQ Cloud
    participant Backend as Flask MQTT Bridge
    participant UI as Dashboard

    loop Every SIM_INTERVAL
        Sim->>Broker: smarthome/sensors/temperature
        Sim->>Broker: smarthome/sensors/humidity
        Sim->>Broker: smarthome/status/fan|light|door|motion
        Broker-->>Backend: Forward subscribed messages
        Backend->>Backend: Update SmartHomeState
        UI->>Backend: GET /api/latest
        Backend-->>UI: Latest state JSON
    end

    UI->>Backend: POST /api/control {device, value}
    Backend->>Broker: smarthome/commands/device
    Broker-->>Sim: Command message
    Sim->>Broker: Updated status topic
    Broker-->>Backend: Updated status
    Backend-->>UI: Refreshed value via next poll
```

## Project Workflow Diagram (Mermaid)

```mermaid
flowchart TD
    A[Start Services] --> B[Backend app.py starts]
    B --> C[MQTT bridge connects]
    A --> D[Simulator sensor_sim.py starts]
    D --> E[Publish telemetry loop]
    E --> F[Backend ingests MQTT]
    F --> G[Update latest state and history]
    G --> H[Dashboard polls REST API]
    H --> I[Render cards and chart]
    I --> J{User sends control?}
    J -- Yes --> K[POST /api/control]
    K --> L[Backend publishes command topic]
    L --> M[Simulator receives command]
    M --> N[Simulator publishes updated status]
    N --> F
    J -- No --> H
```

## PNG Asset

A placeholder architecture image is available at `docs/architecture.png` and can be replaced with a polished export using the prompt in `docs/architecture.png.prompt.md`.
