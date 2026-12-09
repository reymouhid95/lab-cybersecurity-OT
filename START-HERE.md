# Start Here

This repository contains two learning routes. Start with the one that matches
the environment you can actually run today.

## Route 1 — M2 OT lab (the stack in `docker-compose.yml`)

A software-only lab: a generic factory made of five Docker containers — OpenPLC
(Modbus TCP), an OPC UA server, a Mosquitto broker, Zeek and an HMI. No
physical process is simulated, so every value must have a defined origin.

Your first session has one route:

1. Read [README.md](README.md) for the container map, the three tags and the
   four exercises.
2. Run `./scripts/start.sh`, then `./scripts/status.sh` and `./scripts/test.sh`.
3. Open **http://127.0.0.1:8090** and confirm `tank_level`, `flow_rate` and
   `pump_state` move.
4. Work through the exercises in the README: baseline, protocol comparison,
   Zeek anomaly detection, secure architecture.

Do not begin with packet captures. Begin by understanding what the process is
supposed to do.

### What counts as a valid data point?

Every value must have a defined provenance. For example:

```text
usine/tank_level
→ Modbus holding register 40001 written by the openplc simulator
→ OPC UA node Usine/tank_level read from Modbus
→ MQTT topic usine/tank_level published every second
→ Zeek conn.log / modbus.log / mqtt.log entry
→ HMI tile
```

Nothing should appear on the HMI because it "looks realistic". If the chain
breaks at one link, that break is itself the observation you have to explain.

### The central question

> If an operator sees a packet or an alarm, can they trace it back to the
> process value it represents — and can they tell an attack from a fault?

A valid answer separates three things: what the logs prove, what you infer
from them, and what you still need to measure.

### Definition of done

You should be able to explain the route above to another engineer **without
reading this page**.

## Route 2 — LNG Carrier Virtual Engineering Lab (the chapters under `docs/`)

The course chapters teach the extended scenario: cargo unloading, power
management, propulsion, alarms, historian and packet evidence, with the
question "a pump reports running, cargo flow has disappeared — why?".

That stack is a different set of services. It is described in
`docker-compose.original.yml` and `compose.production.yml`, and it is **not**
started by `./scripts/start.sh`; the `./labctl build` and `./labctl up`
commands target it and expect those vessel services to be present in
`docker-compose.yml`.

If you want to work on it, read [the course home](docs/index.md) first, then
the [visual process guide](docs/00-learning/visual-guide.md) and
[safe first run](docs/04-build/first-run.md).

## After Route 1 works

1. Establish a normal baseline and explain every observation in it.
2. Compare Modbus, OPC UA and MQTT as evidence, not as marketing.
3. Build one detection rule from Zeek logs, with a threshold and known false
   positives.
4. Redesign the architecture and justify each control you add.

The target skill is not "Docker started". It is the ability to explain a state
transition from process value to packet to operator consequence.

## Related documents

- [ARCHITECTURE.md](ARCHITECTURE.md) — container and network map of Route 1
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) — diagnostics
- [SECURITY.md](SECURITY.md) — limits and restrictions of the lab
