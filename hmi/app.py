#!/usr/bin/env python3
"""Small read-only OT overview with a deliberately scoped local pump control."""

import base64
import json
import os
import secrets
import socket
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


HERE = Path(__file__).resolve().parent
LOG_DIR = Path("/logs")
SERVICE_LOG_DIR = Path("/service-logs")
HMI_LOG_DIR = Path("/tmp")
LOG_FILES = {
    "openplc-log": (SERVICE_LOG_DIR, "openplc.log"),
    "opcua-log": (SERVICE_LOG_DIR, "opcua.log"),
    "mqtt-log": (SERVICE_LOG_DIR, "mqtt.log"),
    "hmi-log": (HMI_LOG_DIR, "hmi.log"),
    "conn": (LOG_DIR, "conn.log"),
    "modbus": (LOG_DIR, "modbus.log"),
    "zeek-mqtt": (LOG_DIR, "mqtt_publish.log"),
    "notice": (LOG_DIR, "notice.log"),
}
OPENPLC = os.getenv("OPENPLC_URL", "http://openplc:8080")
API_TOKEN = os.getenv("API_TOKEN", "").strip()
HMI_USER = os.getenv("HMI_USER", "operator")
HMI_PASSWORD = os.getenv("HMI_PASSWORD", "").strip()


def authorizes(header_value: str | None, path: str = "/") -> bool:
    """Role gate for the HMI: no password configured means the lab stays open.

    /health stays open so the container healthcheck keeps working in both modes.
    """
    if path == "/health" or not HMI_PASSWORD:
        return True
    if not header_value or not header_value.startswith("Basic "):
        return False
    supplied = header_value.removeprefix("Basic ")
    expected = base64.b64encode(f"{HMI_USER}:{HMI_PASSWORD}".encode()).decode()
    return secrets.compare_digest(supplied, expected)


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
    _hmi_log = open(HMI_LOG_DIR / "hmi.log", "a", buffering=1)
    sys.stdout = TeeStream(sys.stdout, _hmi_log)
    sys.stderr = TeeStream(sys.stderr, _hmi_log)
except OSError:
    pass


def http_json(url: str, *, data: dict | None = None) -> dict:
    body = json.dumps(data).encode() if data is not None else None
    headers = {"Content-Type": "application/json"}
    if data is not None and API_TOKEN:
        headers["Authorization"] = f"Bearer {API_TOKEN}"
    request = Request(url, data=body, headers=headers)
    with urlopen(request, timeout=1.5) as response:
        return json.loads(response.read())


def tcp_up(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=0.8):
            return True
    except OSError:
        return False


def service_state() -> dict:
    try:
        http_json(f"{OPENPLC}/health")
        values = http_json(f"{OPENPLC}/api/status")
        openplc = {"up": True, "detail": "API et simulateur accessibles"}
    except (HTTPError, URLError, TimeoutError, OSError, ValueError):
        values = {}
        openplc = {"up": False, "detail": "API ou simulateur indisponible"}

    opcua_up = tcp_up("opcua", 4840)
    mqtt_up = tcp_up("mqtt", 1883)
    zeek_logs = []
    for key, (directory, filename) in LOG_FILES.items():
        path = directory / filename
        if path.is_file():
            stat = path.stat()
            zeek_logs.append({"key": key, "file": filename, "bytes": stat.st_size, "updated": stat.st_mtime})

    telemetry = LOG_DIR / "telemetry.log"
    zeek_fresh = telemetry.is_file() and time.time() - telemetry.stat().st_mtime < 90
    return {
        "timestamp": time.time(),
        "values": values,
        "services": {
            "openplc": openplc,
            "opcua": {"up": opcua_up, "detail": "Port TCP 4840 accessible" if opcua_up else "Port TCP 4840 indisponible"},
            "mqtt": {"up": mqtt_up, "detail": "Port TCP 1883 accessible" if mqtt_up else "Port TCP 1883 indisponible"},
            "hmi": {"up": True, "detail": "Interface de supervision accessible"},
            "zeek": {
                "up": zeek_fresh,
                "detail": "Collecteur actif — télémétrie récente" if zeek_fresh else "Télémétrie Zeek absente ou ancienne",
                "logs": zeek_logs,
            },
        },
    }


class Handler(BaseHTTPRequestHandler):
    server_version = "UsineHMI/1.0"

    def send(self, body: bytes, content_type: str, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, payload: dict, status: int = 200) -> None:
        self.send(json.dumps(payload).encode(), "application/json; charset=utf-8", status)

    def deny(self) -> None:
        body = "Authentification requise (rôle opérateur)".encode()
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Lab M2", charset="UTF-8"')
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if not authorizes(self.headers.get("Authorization"), self.path):
            self.deny()
            return
        if self.path == "/":
            self.send((HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path in ("/app.css", "/app.js"):
            asset = HERE / self.path.lstrip("/")
            self.send(asset.read_bytes(), "text/css; charset=utf-8" if self.path.endswith("css") else "text/javascript; charset=utf-8")
        elif self.path == "/health":
            self.send_json({"ready": True, "service": "hmi"})
        elif self.path == "/api/status":
            self.send_json(service_state())
        elif self.path.startswith("/api/logs/"):
            key = self.path.removeprefix("/api/logs/").split("?", 1)[0]
            file_spec = LOG_FILES.get(key)
            if not file_spec:
                self.send_json({"error": "journal inconnu"}, 404)
                return
            directory, filename = file_spec
            path = directory / filename
            if not path.is_file():
                self.send_json({"file": filename, "path": f"{directory}/{filename}", "available": False, "lines": []})
                return
            try:
                lines = path.read_text(errors="replace").splitlines()[-250:]
                self.send_json({"file": filename, "path": f"{directory}/{filename}", "available": True, "lines": lines})
            except OSError:
                self.send_json({"file": filename, "path": f"{directory}/{filename}", "available": False, "lines": []}, 503)
        else:
            self.send_json({"error": "not found"}, 404)

    def do_POST(self) -> None:  # noqa: N802
        if not authorizes(self.headers.get("Authorization"), self.path):
            self.deny()
            return
        if self.path != "/api/pump":
            self.send_json({"error": "not found"}, 404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(min(length, 4096)))
            state = payload.get("pump_state")
            if state not in (0, 1) or isinstance(state, bool):
                raise ValueError
            result = http_json(f"{OPENPLC}/api/control/pump", data={"pump_state": state})
            self.send_json(result)
        except (ValueError, TypeError, json.JSONDecodeError):
            self.send_json({"error": "pump_state doit valoir 0 ou 1"}, 400)
        except (HTTPError, URLError, TimeoutError, OSError):
            self.send_json({"error": "commande refusée : OpenPLC indisponible"}, 502)

    def log_message(self, fmt: str, *args: object) -> None:
        print(f"{self.address_string()} {fmt % args}", flush=True)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8090), Handler).serve_forever()
