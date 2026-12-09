import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]/"src"))
from fleet_telemetry.config import load_config
from fleet_telemetry.validation import validate, dedupe
from fleet_telemetry.features import build_features
from fleet_telemetry.scoring import score
from fleet_telemetry.maintenance import maintenance_window
from fleet_telemetry.drift import drift_check
from fleet_telemetry.service import run
from fleet_telemetry.ingest import micro_batches
BASE=pathlib.Path(__file__).resolve().parents[1]
CFG=load_config(BASE/"config/telemetry.json")
GOOD=json.loads((BASE/"examples/telemetry_good.json").read_text())
BAD=json.loads((BASE/"examples/telemetry_anomalous.json").read_text())
def test_good_all_accepted():
    r=run(GOOD,CFG); assert len(r["accepted"])==3 and r["quarantine"]==[]
def test_anomalous_quarantined():
    r=run(BAD,CFG); assert len(r["quarantine"])>=2 and len(r["accepted"])==1
def test_duplicate_detected():
    uniq,dups=dedupe(GOOD+GOOD[:1]); assert len(dups)==1
def test_high_temp_flagged():
    assert "engine_temp_over_limit" in validate(BAD[0],CFG)
def test_features_bounded():
    f=build_features(GOOD[0]); assert 0<=f["temp_ratio"]<=1.2
def test_scoring_bands():
    s=score(build_features(GOOD[2]),CFG); assert s["band"] in ("watch","high")
def test_normal_band():
    s=score(build_features(GOOD[0]),CFG); assert s["band"]=="normal"
def test_maintenance_urgent_for_high():
    m=maintenance_window({"vehicle_id":"X","band":"high"},CFG); assert m["priority"]=="urgent" and m["window_hours"]==72
def test_drift_no_drift_on_baseline_like():
    d=drift_check(GOOD,{"engine_temp_c":90.0},CFG); assert "engine_temp_c" in d
def test_micro_batches():
    assert len(list(micro_batches(GOOD,size=2)))==2
def test_checkpoint_count():
    r=run(GOOD,CFG); assert r["checkpoint"]["count"]==3
