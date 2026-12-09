# Fleet Telemetry Reliability Analytics

Vehicle telemetry ingestion, reliability features, failure-risk scoring
and maintenance windows, built as a production package rather than a
notebook.

Built from hands-on work with automotive telemetry pipelines: containerised
Python and PySpark ETL for continuously updating vehicle data, with
orchestration, quality gates and monitoring around it. This recreation
uses synthetic telemetry only.

## Pipeline at a glance

```
telemetry -> micro-batches + checkpoint -> validation -> quarantine on failure
valid records -> reliability features -> transparent risk score + top driver
risk band -> maintenance window (urgent / planned / routine)
fleet means -> drift check vs baseline
```

## What it does

- **Streaming-style ingestion** - records are processed in micro-batches
  with a checkpoint of the last key and count, so a restart can resume.
- **Validation before scoring** - missing ids, temperature and vibration
  over configured limits, and low battery are quarantined with reasons;
  duplicate vehicle/timestamp keys are quarantined as duplicates.
- **Reliability features** - temperature, vibration, error rate and
  operating-hours age, each normalised against its limit or scale.
- **Transparent risk scoring** - a weighted sum from config, with watch
  and high bands, the top driver named, and all drivers ranked. No
  black-box model and no invented accuracy claim.
- **Maintenance windows** - high risk gets an urgent window, watch gets
  a planned window, normal stays routine, all from config.
- **Drift checks** - current fleet means are compared with a baseline;
  a shift beyond the configured percentage is flagged per signal.

## Quick start

```bash
pip install -e .
python -m fleet_telemetry
pytest -q
```

The demo scores a good batch, quarantines an anomalous batch (over-limit
temperature, missing vehicle id, duplicate key), and runs the drift check.

## Layout

```
config/telemetry.json         limits, weights, bands, drift, windows
examples/                     synthetic good / anomalous batches, baseline
src/fleet_telemetry/
  ingest.py                   micro-batches, checkpoint, loading
  validation.py               limit checks, duplicate keys
  features.py                 normalised reliability features
  scoring.py                  weighted risk score, band, drivers
  maintenance.py              window and priority from band
  drift.py                    mean-shift drift vs baseline
  service.py                  run: ingest, validate, score, window
  cli.py                      demo
tests/                        pytest suite (11 tests)
docs/design.md                checkpoint, transparency, drift rationale
```

## Design choices

- **Quarantine, never silently drop.** A bad record is kept with its
  reasons, so a sensor fault is visible instead of hidden.
- **Scores explain themselves.** Every score names its top driver, so a
  maintenance team can act without trusting a number blindly.
- **Drift is a fleet signal.** One vehicle drifting is a vehicle problem;
  the whole fleet drifting is usually a sensor or firmware problem.

Synthetic data only. No real datasets, credentials, or proprietary code.
