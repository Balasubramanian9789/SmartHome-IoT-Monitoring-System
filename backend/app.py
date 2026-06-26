import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from mqtt_client import MQTTBridge, SmartHomeState


BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
CORS(app, resources={r"/api/*": {"origins": "*"}})

state = SmartHomeState(max_history=1000)
mqtt_bridge = MQTTBridge(state)
mqtt_started = False


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify(
        {
            "status": "ok",
            "service": "SmartHome IoT Backend",
            "mqtt_host": os.getenv("MQTT_HOST", "not-configured"),
        }
    )


@app.route("/api/latest", methods=["GET"])
def get_latest():
    return jsonify(state.latest())


@app.route("/api/history", methods=["GET"])
def get_history():
    try:
        limit = int(request.args.get("limit", 60))
    except (TypeError, ValueError):
        limit = 60
    return jsonify({"count": limit, "items": state.history(limit=limit)})


@app.route("/api/control", methods=["POST"])
def control_device():
    body = request.get_json(silent=True) or {}
    device = body.get("device")
    value = body.get("value")

    if device not in {"fan", "light", "door"}:
        return jsonify({"error": "device must be one of: fan, light, door"}), 400

    mqtt_bridge.publish_command(device, value)
    # Optimistic state update keeps the UI responsive while device status catches up via MQTT.
    state.update({device: value})
    return jsonify({"status": "accepted", "device": device, "value": value})


@app.route("/api/topics", methods=["GET"])
def mqtt_topics():
    root = os.getenv("MQTT_TOPIC_ROOT", "smarthome")
    return jsonify(
        {
            "publish": [
                f"{root}/sensors/temperature",
                f"{root}/sensors/humidity",
                f"{root}/status/fan",
                f"{root}/status/light",
                f"{root}/status/door",
                f"{root}/status/motion",
            ],
            "subscribe": [f"{root}/commands/+"],
        }
    )


@app.route("/api/mqtt-status", methods=["GET"])
def mqtt_status() -> Any:
    return jsonify(
        {
            "mqtt_started": mqtt_started,
            "connected": mqtt_bridge.connected,
            "host": os.getenv("MQTT_HOST", "not-configured"),
            "port": int(os.getenv("MQTT_PORT", "8883")),
            "topic_root": os.getenv("MQTT_TOPIC_ROOT", "smarthome"),
        }
    )


def start_mqtt() -> None:
    global mqtt_started
    if mqtt_started:
        return

    auto_start = os.getenv("START_MQTT_ON_BOOT", "true").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }
    if not auto_start:
        return

    try:
        mqtt_bridge.connect_and_start()
        mqtt_started = True
        print("[APP] MQTT bridge started")
    except Exception as exc:
        mqtt_started = False
        print(f"[APP] MQTT bridge startup skipped: {exc}")


start_mqtt()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
