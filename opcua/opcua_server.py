#!/usr/bin/env python3
"""Serveur OPC UA pédagogique exposant les trois tags lus depuis Modbus."""

import asyncio
import os
import signal
import sys

from asyncua import Server, ua
from pymodbus.client import ModbusTcpClient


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
    _opcua_log = open("/service-logs/opcua.log", "a", buffering=1)
    sys.stdout = TeeStream(sys.stdout, _opcua_log)
    sys.stderr = TeeStream(sys.stderr, _opcua_log)
except OSError:
    pass

MODBUS_HOST = os.getenv("MODBUS_HOST", "openplc")
MODBUS_PORT = int(os.getenv("MODBUS_PORT", "502"))
OPCUA_HOST = os.getenv("OPCUA_HOST", "0.0.0.0")
OPCUA_PORT = int(os.getenv("OPCUA_PORT", "4840"))
OPCUA_ENABLE_AUTH = os.getenv("OPCUA_ENABLE_AUTH", "false").lower() == "true"


def read_modbus(client):
    if not client.connected:
        client.connect()

    response = client.read_holding_registers(address=1, count=3, device_id=1)
    if response.isError():
        raise RuntimeError(f"Erreur Modbus : {response}")

    tank_level, flow_rate, pump_state = response.registers
    return {
        "tank_level": tank_level,
        "flow_rate": flow_rate,
        "pump_state": pump_state,
    }


def validate_auth_config(enable_auth=OPCUA_ENABLE_AUTH):
    """Refuse to start instead of pretending the OPC UA server is protected.

    Asking for authentication must never silently downgrade to an open server:
    a lab that lies about its protection teaches the wrong lesson.
    """
    if enable_auth:
        raise SystemExit(
            "OPCUA_ENABLE_AUTH=true : l'authentification OPC UA n'est pas implémentée "
            "dans cette version. Le serveur refuse de démarrer plutôt que de fonctionner "
            "sans protection. Laissez OPCUA_ENABLE_AUTH=false pour le TP et consultez "
            "SECURITY.md."
        )


async def main():
    validate_auth_config()
    server = Server()
    await server.init()
    server.set_endpoint(f"opc.tcp://{OPCUA_HOST}:{OPCUA_PORT}/usine")
    server.set_server_name("Usine générique - Lab M2")

    objects = server.nodes.objects
    usine = await objects.add_object(ua.NodeId("Usine", 2), "Usine")
    variables = {
        "tank_level": await usine.add_variable(ua.NodeId("tank_level", 2), "tank_level", 0),
        "flow_rate": await usine.add_variable(ua.NodeId("flow_rate", 2), "flow_rate", 0),
        "pump_state": await usine.add_variable(ua.NodeId("pump_state", 2), "pump_state", 0),
        "source_status": await usine.add_variable(ua.NodeId("source_status", 2), "source_status", "UNKNOWN"),
    }

    for variable in variables.values():
        await variable.set_writable(False)

    modbus_client = ModbusTcpClient(MODBUS_HOST, port=MODBUS_PORT)

    async def update_loop():
        while True:
            try:
                values = await asyncio.to_thread(read_modbus, modbus_client)
                await variables["tank_level"].write_value(values["tank_level"])
                await variables["flow_rate"].write_value(values["flow_rate"])
                await variables["pump_state"].write_value(values["pump_state"])
                await variables["source_status"].write_value("CONNECTED")
                print("Valeurs Modbus publiées dans OPC UA", flush=True)
            except Exception as exc:
                await variables["source_status"].write_value("DISCONNECTED")
                print(f"OpenPLC/Modbus indisponible : {exc}", flush=True)
                try:
                    modbus_client.close()
                except Exception:
                    pass

            await asyncio.sleep(2)

    async with server:
        print(f"Serveur OPC UA démarré sur opc.tcp://0.0.0.0:{OPCUA_PORT}/usine", flush=True)
        updater = asyncio.create_task(update_loop())
        await asyncio.Future()
        updater.cancel()


if __name__ == "__main__":
    asyncio.run(main())
