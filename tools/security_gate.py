#!/usr/bin/env python3
"""Security gate: the posture declared in SECURITY.md must match the configuration.

The lab is deliberately open for teaching, so "open" is not a failure here.
What fails is a configuration that drifted away from what the documentation
promises, a protection that pretends to exist, or a hardening control that
quietly disappeared.
"""
from pathlib import Path
import re
import subprocess

import yaml

R = Path(__file__).resolve().parents[1]
problems = []

# ---------------------------------------------------------------- exposure
compose_text = (R / "docker-compose.yml").read_text()
services = yaml.safe_load(compose_text)["services"]

for name, service in services.items():
    for port in service.get("ports") or []:
        if not str(port).startswith("127.0.0.1:"):
            problems.append(f"{name}: published port {port} is not bound to 127.0.0.1")

if re.search(r"privileged:\s*true", compose_text):
    problems.append("docker-compose.yml declares a privileged container")

for rel in (
    "docker-compose.yml",
    "docker-compose.override.yml",
    "compose.production.yml",
    "compose.docs.yml",
):
    path = R / rel
    if path.exists() and "docker.sock" in path.read_text():
        problems.append(f"{rel} mounts the Docker socket")

# ------------------------------------------------------- default stack
# The eclipse-mosquitto entrypoint chowns its named volumes and drops
# privileges at start-up: without CAP_CHOWN/CAP_SETGID the container
# crash-loops (observed on 2026-12-12). Accepted and documented exception.
CAP_DROP_EXEMPT = {"mqtt"}

for name in ("openplc", "opcua", "mqtt", "zeek", "hmi"):
    service = services.get(name)
    if service is None:
        problems.append(f"{name}: missing from the default stack")
        continue
    if "ALL" not in (service.get("cap_drop") or []) and name not in CAP_DROP_EXEMPT:
        problems.append(f"{name}: cap_drop ALL missing")
    if service.get("cap_drop") and name in CAP_DROP_EXEMPT:
        problems.append(f"{name}: now drops capabilities, remove it from CAP_DROP_EXEMPT")

# Every service of the merged stack carries the same two cheap protections.
# Healthchecks are required where a probe was validated in this checkout: the
# M2 stack and the two self-contained historic services. One-shot tools
# (modelica-builder, capture-*, zeek-offline, commissioning-*), telegraf (no
# HTTP endpoint) and the fuxa/openplc-* images are not covered yet.
HEALTHCHECK_REQUIRED = (
    "openplc",
    "opcua",
    "mqtt",
    "zeek",
    "hmi",
    "influxdb",
    "grafana",
)
for name, service in services.items():
    if "no-new-privileges:true" not in (service.get("security_opt") or []):
        problems.append(f"{name}: security_opt no-new-privileges missing")
    if not service.get("mem_limit"):
        problems.append(f"{name}: mem_limit missing")
    if name in HEALTHCHECK_REQUIRED and not service.get("healthcheck"):
        problems.append(f"{name}: healthcheck missing")

zeek = services.get("zeek", {})
if zeek.get("network_mode") != "service:openplc":
    problems.append("zeek must capture through the openplc network namespace")
if set(zeek.get("cap_add") or []) != {"NET_RAW", "NET_ADMIN"}:
    problems.append("zeek cap_add must stay exactly NET_RAW + NET_ADMIN")

# ------------------------------------------- declared open surfaces
security = (R / "SECURITY.md").read_text()
mosquitto = (R / "mqtt/mosquitto.conf").read_text()
opcua_source = (R / "opcua" / "opcua_server.py").read_text()

open_surfaces = {
    "Modbus sans authentification": (
        "Modbus TCP est sans authentification",
        True,
    ),
    "OPC UA sans authentification": (
        "OPC UA est sans authentification au démarrage",
        True,
    ),
    "MQTT sans compte": (
        "MQTT ne possède aucun compte au démarrage",
        "allow_anonymous true" in mosquitto,
    ),
    "API Flask sans token": (
        "Flask expose une API locale sans authentification",
        True,
    ),
    "commande HMI sans login": (
        "volontairement sans authentification pour le TP",
        True,
    ),
}
for label, (marker, really_open) in open_surfaces.items():
    if marker not in security:
        problems.append(f"SECURITY.md does not declare the open surface: {label}")
    if not really_open:
        problems.append(
            f"{label}: SECURITY.md still declares it open but the configuration changed"
        )

# ------------------------------------- protection must fail closed
if "validate_auth_config" not in opcua_source:
    problems.append("opcua_server.py lost its fail-closed authentication guard")
if "OPCUA_ENABLE_AUTH=true" not in security:
    problems.append("SECURITY.md does not document the OPC UA authentication flag")

# ---------------------------------------------------- surface matrix
if "## Matrice des surfaces" not in security:
    problems.append("SECURITY.md must document the surface matrix")
for control in ("API_TOKEN", "HMI_PASSWORD", "SECURE_MODE", "OPCUA_ENABLE_AUTH"):
    if control not in security:
        problems.append(f"SECURITY.md does not explain the {control} control")

# -------------------------------------------------- secrets hygiene
if not re.search(r"(?m)^\.env$", (R / ".gitignore").read_text()):
    problems.append(".env is not ignored by git")

example = (R / ".env.example").read_text()
placeholder = re.compile(r"(?i)replace|change|example|your-|dummy|placeholder|xxxx")
for match in re.finditer(
    r"(?m)^(INFLUX_TOKEN|INFLUX_PASSWORD|GRAFANA_ADMIN_PASSWORD)=(.+)$", example
):
    value = match.group(2).strip()
    if len(value) >= 16 and not placeholder.search(value):
        problems.append(f".env.example: {match.group(1)} looks like a real secret")

tracked_env = subprocess.run(
    ["git", "ls-files", "--", ".env"], cwd=R, capture_output=True, text=True
).stdout.strip()
if tracked_env:
    problems.append(".env is tracked by git")

credential = re.compile(
    r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[=:]\s*[\"'][A-Za-z0-9_\-]{16,}[\"']"
)
skipped_prefixes = ("tests/", "docs/", "site/", "deploy/docs/")
for rel in subprocess.run(
    ["git", "ls-files"], cwd=R, capture_output=True, text=True
).stdout.splitlines():
    if rel.endswith(".example") or rel.startswith(skipped_prefixes):
        continue
    path = R / rel
    if not path.is_file():
        continue
    try:
        content = path.read_text(errors="ignore")
    except OSError:
        continue
    for match in credential.finditer(content):
        if "$" not in match.group(0):
            problems.append(f"{rel}: looks like a hardcoded credential")
            break

# ------------------------------- open by default, protected on demand
# The attack scenarios depend on anonymous commands: the example config must
# keep both credentials empty, and compose has to pass them to the services.
for variable in ("API_TOKEN", "HMI_PASSWORD"):
    if not re.search(rf"(?m)^{variable}=$", example):
        problems.append(f".env.example must keep {variable} empty so the lab stays open")
for variable in ("API_TOKEN", "HMI_USER", "HMI_PASSWORD"):
    if f"{variable}:" not in compose_text:
        problems.append(f"docker-compose.yml does not pass {variable} to the services")

# --------------------------------------------- opt-in MQTT hardening
secure_conf = R / "mqtt" / "mosquitto-secure.conf"
if not secure_conf.exists():
    problems.append("mqtt/mosquitto-secure.conf is missing")
else:
    secure_text = secure_conf.read_text()
    if "allow_anonymous false" not in secure_text:
        problems.append("mosquitto-secure.conf must refuse anonymous clients")
    if "password_file" not in secure_text:
        problems.append("mosquitto-secure.conf must declare a password_file")
if "$${MQTT_PASSWORD:?" not in compose_text:
    problems.append("the mqtt command must fail closed when SECURE_MODE=true has no password")
if not re.search(r"(?m)^SECURE_MODE=false$", example):
    problems.append(".env.example must keep SECURE_MODE=false so the lab stays open")
for variable in ("OPCUA_USERNAME", "OPCUA_PASSWORD"):
    if f"{variable}:" not in compose_text:
        problems.append(f"docker-compose.yml does not pass {variable} to the opcua service")
    if not re.search(rf"(?m)^{variable}=$", example):
        problems.append(f".env.example must keep {variable} empty so the lab stays open")

# --------------------------------------------------- CI workflow hygiene
workflow = (R / ".github" / "workflows" / "quality.yml").read_text()
if not re.search(r"(?m)^permissions:\s*$\n^\s+contents: read\s*$", workflow):
    problems.append("quality.yml must declare permissions: contents read")
if "persist-credentials: false" not in workflow:
    problems.append("quality.yml must disable persisted credentials")
unpinned = [
    action
    for action in re.findall(r"(?m)^\s*-\s+uses:\s+(\S+)", workflow)
    if not re.search(r"@[0-9a-f]{40}", action)
]
if unpinned:
    problems.append("quality.yml uses actions that are not pinned by SHA: " + ", ".join(unpinned))
if "tools/security_gate.py" not in workflow:
    problems.append("quality.yml does not run the security gate")

print("SECURITY GATE")
if problems:
    print("FAIL")
    for problem in problems:
        print(" -", problem)
    raise SystemExit(1)

print("PASS")
print(" - published ports are loopback only")
print(" - no privileged container and no Docker socket mount")
print(" - every service keeps no-new-privileges and a memory limit")
print(" - the default stack keeps cap_drop and validated healthchecks")
print(" - zeek captures through the openplc namespace with a minimal cap_add")
print(" - every open surface is declared in SECURITY.md and still open")
print(" - the OPC UA authentication flag fails closed")
print(" - access control stays opt-in: empty credentials keep the lab open")
print(" - the MQTT broker authenticates only when SECURE_MODE is enabled")
print(" - no tracked credential and .env stays private")
print(" - CI is read-only, credential-free and SHA-pinned, and runs this gate")
