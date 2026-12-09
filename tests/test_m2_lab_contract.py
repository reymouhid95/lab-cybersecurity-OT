"""Contract of the M2 teaching lab that ``docker-compose.yml`` actually runs.

Vessel-stack contracts are asserted against ``docker-compose.original.yml``;
this file pins the environment students start with ``./scripts/start.sh`` so
the default Compose file cannot drift without a failing test.
"""
from pathlib import Path

import yaml

COMPOSE = Path("docker-compose.yml")

LAB_SERVICES = {"openplc", "opcua", "mqtt", "zeek", "hmi"}
LAB_ADDRESSES = {
    "openplc": "172.20.0.10",
    "opcua": "172.20.0.20",
    "mqtt": "172.20.0.30",
    "zeek": "172.20.0.40",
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


def test_lab_services_network_and_fixed_addresses():
    d = load()
    assert set(d["services"]) == LAB_SERVICES
    assert set(d["networks"]) == {"usine-net"}
    assert d["networks"]["usine-net"]["ipam"]["config"][0]["subnet"] == "172.20.0.0/24"
    addresses = {
        name: svc["networks"]["usine-net"]["ipv4_address"]
        for name, svc in d["services"].items()
    }
    assert addresses == LAB_ADDRESSES


def test_lab_ports_are_loopback_only_and_match_the_documented_map():
    d = load()
    for name, svc in d["services"].items():
        host_ports = set()
        for mapping in svc.get("ports", []) or []:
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
    for name, svc in d["services"].items():
        assert "healthcheck" in svc, name
        assert svc.get("restart") == "unless-stopped", name
        assert svc.get("mem_limit"), name
        assert svc.get("logging", {}).get("options", {}).get("max-size"), name
