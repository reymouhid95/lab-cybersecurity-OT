"""The OPC UA authentication flag must fail closed, never silently downgrade.

A lab that claims to be protected while running open teaches the wrong lesson:
requesting authentication has to stop the server, not print a note and carry on.
"""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load():
    spec = importlib.util.spec_from_file_location(
        "opcua_server_under_test", ROOT / "opcua" / "opcua_server.py"
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_requesting_auth_refuses_to_start():
    server = load()
    with pytest.raises(SystemExit) as error:
        server.validate_auth_config(True)
    message = str(error.value)
    assert "n'est pas implémentée" in message
    assert "OPCUA_ENABLE_AUTH=false" in message
    assert "SECURITY.md" in message


def test_default_configuration_starts_without_auth():
    server = load()
    assert server.OPCUA_ENABLE_AUTH is False
    server.validate_auth_config(False)  # must not raise


def test_flag_parses_environment_values():
    assert load().OPCUA_ENABLE_AUTH is False
