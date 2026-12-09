import json
from dataclasses import dataclass
from pathlib import Path
@dataclass(frozen=True)
class Config:
    dataset: str; risk_thresholds: dict; weights: dict; limits: dict; drift: dict; maintenance: dict
def load_config(path):
    d=json.loads(Path(path).read_text())
    return Config(d["dataset"], d.get("risk_thresholds",{"watch":0.35,"high":0.65}), d.get("weights",{}), d.get("limits",{}), d.get("drift",{}), d.get("maintenance",{}))
