import json
from pathlib import Path
class Checkpoint:
    def __init__(self): self.last_key=None; self.count=0
    def advance(self, record):
        self.last_key=(record.get("vehicle_id"), record.get("ts")); self.count+=1
def load_records(path): return json.loads(Path(path).read_text())
def micro_batches(records, size=2):
    for i in range(0,len(records),size): yield records[i:i+size]
