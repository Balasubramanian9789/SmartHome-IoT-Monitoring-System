import json
import os
import random
import ssl
import time
from datetime import datetime, timezone
from pathlib import Path

import paho.mqtt.client as mqtt
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


MQTT_HOST = os.getenv("MQTT_HOST", "")
MQTT_PORT = int(os.getenv("MQTT_PORT", "8883"))
MQTT_USERNAME = os.getenv("MQTT_USERNAME", "")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "")
MQTT_CLIENT_ID = os.getenv("MQTT_CLIENT_ID", "smarthome-simulator")
TOPIC_ROOT = os.getenv("MQTT_TOPIC_ROOT", "smarthome")
PUBLISH_INTERVAL_SECONDS = float(os.getenv("SIM_INTERVAL", "2.0"))


SIM_STATE = {
    "fan": False,
    "light": False,
    "door": "closed",
}


def bounded(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def publish(client: mqtt.Client, topic: str, value):
    payload = {
        "value": value,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    client.publish(topic, json.dumps(payload), qos=1)


def on_connect(client: mqtt.Client, userdata, flags, reason_code, properties):
    print(f"[SIM] Connected with reason code: {reason_code}")
    client.subscribe(f"{TOPIC_ROOT}/commands/+", qos=1)


def on_message(client: mqtt.Client, userdata, msg: mqtt.MQTTMessage):
    topic = msg.topic
    if not topic.startswith(f"{TOPIC_ROOT}/commands/"):
        return

    try:
        data = json.loads(msg.payload.decode("utf-8"))
    except json.JSONDecodeError:
        return

    device = str(data.get("device", "")).strip().lower()
    value = data.get("value")

    if device == "fan":
        SIM_STATE["fan"] = bool(value)
        publish(client, f"{TOPIC_ROOT}/status/fan", SIM_STATE["fan"])
    elif device == "light":
        SIM_STATE["light"] = bool(value)
        publish(client, f"{TOPIC_ROOT}/status/light", SIM_STATE["light"])
    elif device == "door":
        normalized = "open" if str(value).strip().lower() == "open" else "closed"
        SIM_STATE["door"] = normalized
        publish(client, f"{TOPIC_ROOT}/status/door", SIM_STATE["door"])


def run() -> None:
    if not MQTT_HOST:
        raise RuntimeError("Set MQTT_HOST before running the simulator.")

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id=MQTT_CLIENT_ID,
        protocol=mqtt.MQTTv311,
    )
    if MQTT_USERNAME:
        client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
    client.tls_set(cert_reqs=ssl.CERT_REQUIRED)
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"[SIM] Connecting to {MQTT_HOST}:{MQTT_PORT}...")
    client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)
    client.loop_start()

    temperature = 23.0
    humidity = 48.0

    try:
        while True:
            temperature = bounded(temperature + random.uniform(-0.5, 0.6), 18.0, 33.0)
            humidity = bounded(humidity + random.uniform(-1.2, 1.0), 30.0, 75.0)

            fan = SIM_STATE["fan"] if random.random() > 0.25 else temperature > 27.0
            light = SIM_STATE["light"] if random.random() > 0.25 else random.random() > 0.45
            door = SIM_STATE["door"] if random.random() > 0.2 else ("open" if random.random() > 0.85 else "closed")
            motion = random.random() > 0.72

            SIM_STATE["fan"] = fan
            SIM_STATE["light"] = light
            SIM_STATE["door"] = door

            publish(client, f"{TOPIC_ROOT}/sensors/temperature", round(temperature, 2))
            publish(client, f"{TOPIC_ROOT}/sensors/humidity", round(humidity, 2))
            publish(client, f"{TOPIC_ROOT}/status/fan", fan)
            publish(client, f"{TOPIC_ROOT}/status/light", light)
            publish(client, f"{TOPIC_ROOT}/status/door", door)
            publish(client, f"{TOPIC_ROOT}/status/motion", motion)

            print(
                "[SIM] temp={:.2f}C hum={:.2f}% fan={} light={} door={} motion={}".format(
                    temperature,
                    humidity,
                    fan,
                    light,
                    door,
                    motion,
                )
            )

            time.sleep(PUBLISH_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("\n[SIM] Stopping...")
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    run()
