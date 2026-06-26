import json
import os
import ssl
import threading
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import paho.mqtt.client as mqtt
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


class SmartHomeState:
    def __init__(self, max_history: int = 500) -> None:
        self._lock = threading.Lock()
        self._history = deque(maxlen=max_history)
        self._latest = {
            "temperature": None,
            "humidity": None,
            "fan": False,
            "light": False,
            "door": "closed",
            "motion": False,
            "updated_at": None,
        }

    def update(self, patch: dict[str, Any]) -> None:
        with self._lock:
            now = datetime.now(timezone.utc).isoformat()
            self._latest.update(patch)
            self._latest["updated_at"] = now
            self._history.append({**self._latest})

    def latest(self) -> dict[str, Any]:
        with self._lock:
            return dict(self._latest)

    def history(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._lock:
            limit = max(1, min(limit, len(self._history)))
            return list(self._history)[-limit:]


class MQTTBridge:
    def __init__(self, state: SmartHomeState) -> None:
        self.state = state
        self.host = os.getenv("MQTT_HOST", "")
        self.port = int(os.getenv("MQTT_PORT", "8883"))
        self.username = os.getenv("MQTT_USERNAME", "")
        self.password = os.getenv("MQTT_PASSWORD", "")
        self.client_id = os.getenv("MQTT_CLIENT_ID", "smarthome-backend")
        self.topic_root = os.getenv("MQTT_TOPIC_ROOT", "smarthome")
        self.connected = False

        self.client = mqtt.Client(
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
            client_id=self.client_id,
            protocol=mqtt.MQTTv311,
        )
        if self.username:
            self.client.username_pw_set(self.username, self.password)

        self.client.tls_set(cert_reqs=ssl.CERT_REQUIRED)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.on_disconnect = self._on_disconnect

    def connect_and_start(self) -> None:
        if not self.host:
            raise RuntimeError("MQTT_HOST is not configured.")
        self.client.connect(self.host, self.port, keepalive=60)
        self.client.loop_start()

    def stop(self) -> None:
        self.connected = False
        self.client.loop_stop()
        self.client.disconnect()

    def publish_command(self, device: str, value: Any) -> None:
        if not self.host:
            return
        topic = f"{self.topic_root}/commands/{device}"
        payload = json.dumps({"device": device, "value": value})
        self.client.publish(topic, payload=payload, qos=1)

    def _on_connect(self, client: mqtt.Client, userdata: Any, flags: Any, reason_code: Any, properties: Any) -> None:
        print(f"[MQTT] Connected with reason code: {reason_code}")
        self.connected = True
        client.subscribe(f"{self.topic_root}/sensors/#", qos=1)
        client.subscribe(f"{self.topic_root}/status/#", qos=1)

    def _on_disconnect(self, client: mqtt.Client, userdata: Any, flags: Any, reason_code: Any, properties: Any) -> None:
        print(f"[MQTT] Disconnected with reason code: {reason_code}")
        self.connected = False

    def _on_message(self, client: mqtt.Client, userdata: Any, msg: mqtt.MQTTMessage) -> None:
        topic = msg.topic
        try:
            data = json.loads(msg.payload.decode("utf-8"))
        except json.JSONDecodeError:
            return

        patch: dict[str, Any] = {}

        if topic.endswith("temperature"):
            patch["temperature"] = round(float(data.get("value", 0.0)), 2)
        elif topic.endswith("humidity"):
            patch["humidity"] = round(float(data.get("value", 0.0)), 2)
        elif topic.endswith("fan"):
            patch["fan"] = bool(data.get("value", False))
        elif topic.endswith("light"):
            patch["light"] = bool(data.get("value", False))
        elif topic.endswith("door"):
            patch["door"] = str(data.get("value", "closed"))
        elif topic.endswith("motion"):
            patch["motion"] = bool(data.get("value", False))

        if patch:
            self.state.update(patch)
