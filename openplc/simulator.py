#!/usr/bin/env python3
"""Simulation légère des trois tags Modbus et publication MQTT du lab cours-m2."""

import os
import signal
import sys
import threading
import time

from flask import Flask, jsonify, request
from paho.mqtt import client as mqtt
from paho.mqtt.enums import CallbackAPIVersion
from pymodbus.simulator import DataType, SimData, SimDevice
from pymodbus.server import StartTcpServer


class TeeStream:
    def __init__(self, console, log_file):
        self.console = console
        self.log_file = log_file

    def write(self, message):
        self.console.write(message)
        self.log_file.write(message)
        return len(message)

    def flush(self):
        self.console.flush()
        self.log_file.flush()


try:
    _openplc_log = open("/service-logs/openplc.log", "a", buffering=1)
    sys.stdout = TeeStream(sys.stdout, _openplc_log)
    sys.stderr = TeeStream(sys.stderr, _openplc_log)
except OSError:
    pass

MODBUS_HOST = os.getenv("MODBUS_HOST", "0.0.0.0")
MODBUS_PORT = int(os.getenv("MODBUS_PORT", "502"))
API_PORT = int(os.getenv("API_PORT", "8080"))
MQTT_HOST = os.getenv("MQTT_HOST", "mqtt")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
INTERVAL = float(os.getenv("SIMULATION_INTERVAL_SECONDS", "2"))

store_lock = threading.RLock()
state = {
    "tank_level": int(os.getenv("TANK_LEVEL_INITIAL", "50")),
    "flow_rate": int(os.getenv("FLOW_RATE_INITIAL", "0")),
    "pump_state": int(os.getenv("PUMP_STATE_INITIAL", "0")),
}

holding = SimData(address=1, count=16, values=[0] * 16, datatype=DataType.REGISTERS)
coils = SimData(address=1, count=16, values=[False] * 16, datatype=DataType.BITS)
discrete = SimData(address=1, count=16, values=[False] * 16, datatype=DataType.BITS)
inputs = SimData(address=1, count=16, values=[0] * 16, datatype=DataType.REGISTERS)
device = SimDevice(id=1, simdata=([coils], [discrete], [holding], [inputs]))
server_context = device

mqtt_client = mqtt.Client(CallbackAPIVersion.VERSION2, client_id="openplc-simulator")

app = Flask(__name__)

API_TOKEN = os.getenv("API_TOKEN", "").strip()


@app.before_request
def require_operator_token():
    """Role gate: reads stay open (viewer), commands need a token (operator).

    Without API_TOKEN the lab stays open, as the teaching scenarios require.
    """
    if request.method != "POST" or not API_TOKEN:
        return None
    if request.headers.get("Authorization", "") == f"Bearer {API_TOKEN}":
        return None
    return jsonify({"error": "API_TOKEN requis pour une commande (rôle opérateur)"}), 401


def publish_state():
    if not mqtt_client.is_connected():
        return

    mqtt_client.publish("usine/tank_level", str(state["tank_level"]), qos=0, retain=False)
    mqtt_client.publish("usine/flow_rate", str(state["flow_rate"]), qos=0, retain=False)
    mqtt_client.publish("usine/pump_state", str(state["pump_state"]), qos=0, retain=False)


def write_modbus_registers():
    with store_lock:
        holding.values = [
            state["tank_level"],
            state["flow_rate"],
            state["pump_state"],
        ] + holding.values[3:]


def simulation_loop():
    direction = 1
    while True:
        with store_lock:
            if state["pump_state"] == 1:
                state["flow_rate"] = 75
                state["tank_level"] -= 1
                if state["tank_level"] <= int(os.getenv("TANK_LEVEL_MIN", "20")):
                    state["tank_level"] = int(os.getenv("TANK_LEVEL_MIN", "20"))
                    state["pump_state"] = 0
                    state["flow_rate"] = 0
            else:
                state["flow_rate"] = 0
                state["tank_level"] += direction
                if state["tank_level"] >= int(os.getenv("TANK_LEVEL_MAX", "100")):
                    direction = -1
                elif state["tank_level"] <= int(os.getenv("TANK_LEVEL_MIN", "20")):
                    direction = 1

        write_modbus_registers()
        publish_state()
        time.sleep(INTERVAL)


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/api/status")
def get_status():
    with store_lock:
        return jsonify(dict(state))


@app.post("/api/control/pump")
def set_pump():
    data = request.get_json(silent=True) or {}
    pump_state = data.get("pump_state")

    if pump_state not in (0, 1, False, True):
        return jsonify({"error": "pump_state doit valoir 0 ou 1"}), 400

    with store_lock:
        state["pump_state"] = 1 if pump_state else 0
        if state["pump_state"] == 0:
            state["flow_rate"] = 0

    write_modbus_registers()
    publish_state()
    return jsonify(dict(state))


def on_mqtt_connect(client, userdata, flags, reason_code, properties):
    """paho-mqtt 2.x (CallbackAPIVersion.VERSION2) passes five arguments."""
    print(f"MQTT connecté ({reason_code})", flush=True)


def on_mqtt_disconnect(client, userdata, disconnect_flags, reason_code, properties):
    """paho-mqtt 2.x (CallbackAPIVersion.VERSION2) passes five arguments.

    A four-argument callback raises TypeError inside the paho network thread,
    which then dies silently: /health keeps answering 200 while `usine/#`
    publications stop for good.
    """
    print(f"MQTT déconnecté ({reason_code})", flush=True)


def mqtt_connect():
    mqtt_client.on_connect = on_mqtt_connect
    mqtt_client.on_disconnect = on_mqtt_disconnect

    try:
        mqtt_client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)
        mqtt_client.loop_start()
    except Exception as exc:
        print(f"MQTT indisponible : {exc}", flush=True)


def start_api():
    app.run(host="0.0.0.0", port=API_PORT, threaded=True, use_reloader=False)


def start_modbus():
    StartTcpServer(context=server_context, address=(MODBUS_HOST, MODBUS_PORT))


def main():
    mqtt_connect()
    write_modbus_registers()

    threading.Thread(target=start_api, daemon=True).start()
    threading.Thread(target=simulation_loop, daemon=True).start()

    print(f"OpenPLC pédagogique — Modbus TCP sur {MODBUS_HOST}:{MODBUS_PORT}", flush=True)
    start_modbus()


if __name__ == "__main__":
    main()
