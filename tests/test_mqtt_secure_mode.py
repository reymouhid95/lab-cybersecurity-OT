"""MQTT stays anonymous for the teaching scenarios and authenticates on demand.

SECURE_MODE=true must pick a configuration that refuses anonymous clients and
must refuse to start without a password, instead of silently running open.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_default_broker_configuration_stays_anonymous():
    text = (ROOT / "mqtt" / "mosquitto.conf").read_text()
    assert "allow_anonymous true" in text
    assert "password_file" not in text


def test_secure_configuration_refuses_anonymous_clients():
    text = (ROOT / "mqtt" / "mosquitto-secure.conf").read_text()
    assert "allow_anonymous false" in text
    assert "password_file /mosquitto/config/passwd" in text


def test_secure_mode_fails_closed_without_a_password():
    compose = (ROOT / "docker-compose.yml").read_text()
    assert "$${MQTT_PASSWORD:?" in compose
    assert "mosquitto_passwd -c -b" in compose
    assert "mosquitto-secure.conf" in compose


def test_example_configuration_keeps_the_broker_open():
    example = (ROOT / ".env.example").read_text()
    assert "SECURE_MODE=false" in example
    assert "MQTT_PASSWORD=" in example
    assert "MQTT_USER=lab" in example
