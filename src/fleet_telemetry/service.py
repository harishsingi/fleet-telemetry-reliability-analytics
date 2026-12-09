from .validation import validate, dedupe
from .features import build_features
from .scoring import score
from .maintenance import maintenance_window
from .ingest import Checkpoint, micro_batches
def run(records, cfg):
    uniq,dups=dedupe(records); accepted=[]; quarantine=[]
    for r in dups: quarantine.append({"record":r,"reasons":["duplicate_key"]})
    cp=Checkpoint()
    for batch in micro_batches(uniq):
        for r in batch:
            reasons=validate(r,cfg)
            if reasons: quarantine.append({"record":r,"reasons":reasons})
            else:
                f=build_features(r); s=score(f,cfg); accepted.append({**s,"maintenance":maintenance_window(s,cfg)}); cp.advance(r)
    return {"accepted":accepted,"quarantine":quarantine,"checkpoint":{"last_key":cp.last_key,"count":cp.count}}
