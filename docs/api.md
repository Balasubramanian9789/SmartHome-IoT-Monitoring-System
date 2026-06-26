# API Documentation

Base URL examples:

- Local: `http://localhost:5000`
- Render: `https://<your-render-service>.onrender.com`

## GET /api/health

Returns service health and MQTT host configuration.

Example response:

```json
{
  "mqtt_host": "cluster.s1.eu.hivemq.cloud",
  "service": "SmartHome IoT Backend",
  "status": "ok"
}
```

## GET /api/latest

Returns latest known state.

Example response:

```json
{
  "temperature": 24.7,
  "humidity": 49.3,
  "fan": false,
  "light": true,
  "door": "closed",
  "motion": false,
  "updated_at": "2026-06-26T09:18:21.031122+00:00"
}
```

## GET /api/history?limit=60

Returns recent state snapshots.

Query params:

- `limit` (optional, default `60`)

Example response:

```json
{
  "count": 60,
  "items": [
    {
      "temperature": 24.4,
      "humidity": 50.1,
      "fan": false,
      "light": true,
      "door": "closed",
      "motion": true,
      "updated_at": "2026-06-26T09:15:05.854022+00:00"
    }
  ]
}
```

## GET /api/topics

Returns configured publish/subscribe topic list.

## GET /api/mqtt-status

Returns MQTT bridge runtime status.

Example response:

```json
{
  "mqtt_started": true,
  "connected": true,
  "host": "cluster.s1.eu.hivemq.cloud",
  "port": 8883,
  "topic_root": "smarthome"
}
```

## POST /api/control

Sends command to MQTT command topic and applies optimistic UI state update.

Request body:

```json
{
  "device": "fan",
  "value": true
}
```

Valid devices:

- `fan`: boolean
- `light`: boolean
- `door`: `open` or `closed`

Example success response:

```json
{
  "status": "accepted",
  "device": "fan",
  "value": true
}
```

Example error response:

```json
{
  "error": "device must be one of: fan, light, door"
}
```
