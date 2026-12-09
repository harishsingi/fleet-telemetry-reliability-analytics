def drift_check(current, baseline, cfg):
    max_pct=cfg.drift.get("max_mean_shift_pct",20.0); out={}
    for k,b in baseline.items():
        if b==0: continue
        cur=sum(r[k] for r in current)/len(current) if current else 0
        shift=round(abs(cur-b)/abs(b)*100,2); out[k]={"baseline":b,"current":round(cur,3),"shift_pct":shift,"drifted":shift>max_pct}
    return out
