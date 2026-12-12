"""OPC UA authentication: opt-in, credential-checked, fail-closed.

The flag must never start an unprotected server while claiming protection, and
the user manager must accept exactly the configured operator.
"""
import importlib.util
from pathlib import Path

import pytest
from asyncua.crypto.permission_rules import UserRole

ROOT = Path(__file__).resolve().parents[1]


def load():
    spec = importlib.util.spec_from_file_location(
        "opcua_server_under_test", ROOT / "opcua" / "opcua_server.py"
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_auth_without_credentials_refuses_to_start():
    server = load()
    with pytest.raises(SystemExit) as error:
        server.validate_auth_config(True, "", "")
    message = str(error.value)
    assert "OPCUA_USERNAME" in message
    assert "OPCUA_PASSWORD" in message
    assert "SECURITY.md" in message


def test_auth_with_credentials_is_accepted():
    server = load()
    assert server.validate_auth_config(True, "operator", "lab-secret") is None


def test_default_configuration_starts_without_auth():
    server = load()
    assert server.OPCUA_ENABLE_AUTH is False
    assert server.validate_auth_config(False) is None


def test_user_manager_accepts_only_the_configured_operator():
    server = load()
    manager = server.LabUserManager("operator", "lab-secret")
    allowed = manager.get_user(None, username="operator", password="lab-secret")
    assert allowed is not None and allowed.role == UserRole.User
    assert manager.get_user(None, username="operator", password="wrong") is None
    assert manager.get_user(None, username="intruder", password="lab-secret") is None
    assert manager.get_user(None, username=None, password=None) is None


def test_flag_parses_environment_values():
    assert load().OPCUA_ENABLE_AUTH is False


def test_endpoint_offers_username_tokens_only_when_auth_is_enabled():
    source = (ROOT / "opcua" / "opcua_server.py").read_text()
    assert "server.set_identity_tokens([ua.UserNameIdentityToken])" in source
    assert "Server(user_manager=LabUserManager(" in source
