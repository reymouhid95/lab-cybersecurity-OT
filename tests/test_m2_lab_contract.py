"""Contract of the M2 teaching lab inside the merged ``docker-compose.yml``.

The same file also carries the LNG Carrier stack behind profile ``vessel``:
a plain ``docker compose up`` must start only the five M2 services, and those
five must keep their fixed addressing, loopback-only ports, capability dropping,
healthchecks, restart policy and log rotation.
"""
from pathlib import Path

import yaml

COMPOSE = Path("docker-compose.yml")

LAB_SERVICES = {"openplc", "opcua", "mqtt", "zeek", "hmi"}
VESSEL_SERVICES = {
    "modelica-builder",
    "cargo-plant",
    "pms-plant",
    "propulsion-plant",
    "cargo-io",
    "pms-io",
    "propulsion-io",
    "openplc-cargo",
    "openplc-pms",
    "openplc-propulsion",
    "alarm-engine",
    "learning-portal",
    "fuxa",
    "influxdb",
    "telegraf",
    "grafana",
    "vessel-coordinator",
}
LAB_ADDRESSES = {
    "openplc": "172.20.0.10",
    "opcua": "172.20.0.20",
    "mqtt": "172.20.0.30",
    "hmi": "172.20.0.50",
}
LAB_HOST_PORTS = {
    "openplc": {"8080", "502"},
    "opcua": {"4840"},
    "mqtt": {"1883"},
    "zeek": set(),
    "hmi": {"8090"},
}


def load():
    return yaml.safe_load(COMPOSE.read_text())


def test_vessel_stack_is_profiled_and_the_lab_is_not():
    d = load()
    services = d["services"]
    assert LAB_SERVICES | VESSEL_SERVICES <= set(services)
    profiled = {name for name, svc in services.items() if "profiles" in svc}
    assert VESSEL_SERVICES <= profiled, sorted(VESSEL_SERVICES - profiled)
    assert not LAB_SERVICES & profiled, sorted(LAB_SERVICES & profiled)


def test_lab_network_and_fixed_addresses():
    d = load()
    assert d["name"] == "usine-m2"
    assert "usine-net" in d["networks"]
    assert d["networks"]["usine-net"]["ipam"]["config"][0]["subnet"] == "172.20.0.0/24"
    addresses = {
        name: svc["networks"]["usine-net"]["ipv4_address"]
        for name, svc in d["services"].items()
        if name in LAB_SERVICES and "networks" in svc
    }
    assert addresses == LAB_ADDRESSES


def test_lab_zeek_captures_through_the_openplc_namespace():
    """Zeek must see OpenPLC traffic: a bridge does not mirror other flows."""
    zeek = load()["services"]["zeek"]
    assert zeek.get("network_mode") == "service:openplc"
    assert "networks" not in zeek
    assert zeek["depends_on"]["openplc"]["condition"] == "service_healthy"


def test_lab_ports_are_loopback_only_and_match_the_documented_map():
    d = load()
    for name in LAB_SERVICES:
        host_ports = set()
        for mapping in d["services"][name].get("ports", []) or []:
            assert mapping.startswith("127.0.0.1:"), (name, mapping)
            host_ports.add(mapping.split(":")[1])
        assert host_ports == LAB_HOST_PORTS[name], (name, host_ports)


def test_lab_containers_drop_capabilities_and_expose_healthchecks():
    d = load()
    for name in ("openplc", "opcua", "zeek", "hmi"):
        svc = d["services"][name]
        assert "ALL" in svc.get("cap_drop", []), name
        assert svc.get("security_opt") == ["no-new-privileges:true"], name
    assert set(d["services"]["zeek"].get("cap_add", [])) == {"NET_RAW", "NET_ADMIN"}
    assert d["services"]["mqtt"]["security_opt"] == ["no-new-privileges:true"]
    for name in LAB_SERVICES:
        svc = d["services"][name]
        assert "healthcheck" in svc, name
        assert svc.get("restart") == "unless-stopped", name
        assert svc.get("mem_limit"), name
        assert svc.get("logging", {}).get("options", {}).get("max-size"), name
