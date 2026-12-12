"""Access control: the lab is open by default and protected on demand.

The teaching scenarios (scenario/attack-scenarios.md) depend on anonymous
commands, so the default must stay open. Setting API_TOKEN or HMI_PASSWORD has
to actually enforce a role instead of merely advertising one.
"""
import base64
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(rel: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def api():
    return load("openplc/simulator.py", "simulator_under_test")


@pytest.fixture
def hmi():
    return load("hmi/app.py", "hmi_under_test")


def test_commands_stay_open_by_default(api):
    """No API_TOKEN means the attack scenarios keep working."""
    client = api.app.test_client()
    try:
        response = client.post("/api/control/pump", json={"pump_state": 1})
        assert response.status_code == 200
        assert client.get("/api/status").status_code == 200
    finally:
        client.post("/api/control/pump", json={"pump_state": 0})


def test_commands_require_the_token_once_configured(api, monkeypatch):
    monkeypatch.setattr(api, "API_TOKEN", "lab-operator-token")
    client = api.app.test_client()
    try:
        # viewer: reads stay open
        assert client.get("/api/status").status_code == 200
        # operator without a token: refused
        refused = client.post("/api/control/pump", json={"pump_state": 1})
        assert refused.status_code == 401
        assert "API_TOKEN" in refused.get_json()["error"]
        # operator with the token: accepted
        allowed = client.post(
            "/api/control/pump",
            json={"pump_state": 1},
            headers={"Authorization": "Bearer lab-operator-token"},
        )
        assert allowed.status_code == 200
        # a wrong token is still refused
        wrong = client.post(
            "/api/control/pump",
            json={"pump_state": 1},
            headers={"Authorization": "Bearer nope"},
        )
        assert wrong.status_code == 401
    finally:
        client.post(
            "/api/control/pump",
            json={"pump_state": 0},
            headers={"Authorization": "Bearer lab-operator-token"},
        )


def test_hmi_stays_open_without_a_password(hmi, monkeypatch):
    monkeypatch.setattr(hmi, "HMI_PASSWORD", "")
    assert hmi.authorizes(None, "/") is True
    assert hmi.authorizes("Basic anything", "/api/pump") is True


def test_hmi_enforces_basic_auth_once_a_password_is_set(hmi, monkeypatch):
    monkeypatch.setattr(hmi, "HMI_PASSWORD", "operator-secret")
    monkeypatch.setattr(hmi, "HMI_USER", "operator")
    token = base64.b64encode(b"operator:operator-secret").decode()
    assert hmi.authorizes(None, "/") is False
    assert hmi.authorizes("Basic d3Jvbmc6d3Jvbmc=", "/") is False
    assert hmi.authorizes(f"Basic {token}", "/") is True
    assert hmi.authorizes(f"Basic {token}", "/api/pump") is True
    # the healthcheck must keep working in secured mode
    assert hmi.authorizes(None, "/health") is True


def test_hmi_forwards_the_operator_token_to_the_api(hmi, monkeypatch):
    captured = {}

    class FakeResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return b'{"pump_state": 1}'

    def fake_urlopen(request, timeout=None):
        captured.update({key.lower(): value for key, value in request.header_items()})
        return FakeResponse()

    monkeypatch.setattr(hmi, "API_TOKEN", "lab-operator-token")
    monkeypatch.setattr(hmi, "urlopen", fake_urlopen)
    hmi.http_json("http://openplc:8080/api/control/pump", data={"pump_state": 1})
    assert captured.get("authorization") == "Bearer lab-operator-token"


def test_readonly_calls_do_not_carry_the_token(hmi, monkeypatch):
    captured = {}

    class FakeResponse:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return b"{}"

    def fake_urlopen(request, timeout=None):
        captured.update({key.lower(): value for key, value in request.header_items()})
        return FakeResponse()

    monkeypatch.setattr(hmi, "API_TOKEN", "lab-operator-token")
    monkeypatch.setattr(hmi, "urlopen", fake_urlopen)
    hmi.http_json("http://openplc:8080/api/status")
    assert "authorization" not in captured
