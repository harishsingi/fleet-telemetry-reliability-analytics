import json, pathlib
from .config import load_config
from .ingest import load_records
from .service import run
from .drift import drift_check
def main():
    base=pathlib.Path(__file__).resolve().parents[2]
    cfg=load_config(base/"config/telemetry.json")
    good=load_records(base/"examples/telemetry_good.json"); bad=load_records(base/"examples/telemetry_anomalous.json")
    print("GOOD:",json.dumps(run(good,cfg),indent=2))
    print("ANOMALOUS:",json.dumps(run(bad,cfg),indent=2))
    baseline=json.loads((base/"examples/baseline.json").read_text())
    print("DRIFT:",json.dumps(drift_check(good,baseline,cfg),indent=2))
if __name__=="__main__": main()
