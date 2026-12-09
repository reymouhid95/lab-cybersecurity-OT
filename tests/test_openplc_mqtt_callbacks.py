"""Regression tests for the paho-mqtt 2.x callbacks of the teaching simulator.

paho-mqtt 2.x (CallbackAPIVersion.VERSION2) calls ``on_disconnect`` with five
positional arguments: ``(client, userdata, disconnect_flags, reason_code,
properties)``. A four-argument callback raises ``TypeError`` inside the paho
network thread; the thread then dies while ``/health`` keeps answering 200, so
``usine/#`` publications stop without any visible failure.
"""
import importlib.util
import inspect
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

pytest.importorskip("paho.mqtt")
pytest.importorskip("pymodbus")
pytest.importorskip("flask")


@pytest.fixture(scope="module")
def simulator():
    spec = importlib.util.spec_from_file_location(
        "openplc_simulator", ROOT / "openplc" / "simulator.py"
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_callbacks_take_the_paho_v2_arity(simulator):
    assert len(inspect.signature(simulator.on_mqtt_connect).parameters) == 5
    assert len(inspect.signature(simulator.on_mqtt_disconnect).parameters) == 5


def test_disconnect_callback_survives_paho_dispatch(simulator):
    from paho.mqtt import client as mqtt
    from paho.mqtt.enums import CallbackAPIVersion, MQTTErrorCode

    broker = mqtt.Client(CallbackAPIVersion.VERSION2, client_id="unit-test")
    broker.on_disconnect = simulator.on_mqtt_disconnect

    if not hasattr(broker, "_do_on_disconnect"):
        pytest.skip("paho-mqtt internal dispatch API changed")

    # Same dispatch paho performs from its network thread after a lost link.
    broker._do_on_disconnect(
        packet_from_broker=False,
        v1_rc=MQTTErrorCode.MQTT_ERR_CONN_LOST,
        reason=None,
        properties=None,
    )


def test_mqtt_connect_binds_named_handlers_without_network(simulator, monkeypatch):
    def refuse(*args, **kwargs):
        raise OSError("unit test: no broker available")

    monkeypatch.setattr(simulator.mqtt_client, "connect", refuse)
    monkeypatch.setattr(simulator.mqtt_client, "loop_start", refuse)

    simulator.mqtt_connect()

    assert simulator.mqtt_client.on_connect is simulator.on_mqtt_connect
    assert simulator.mqtt_client.on_disconnect is simulator.on_mqtt_disconnect
