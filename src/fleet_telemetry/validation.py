def validate(record, cfg):
    reasons=[]
    if not record.get("vehicle_id"): reasons.append("missing_vehicle_id")
    if record.get("engine_temp_c") is None: reasons.append("missing_engine_temp")
    elif record["engine_temp_c"]>cfg.limits.get("engine_temp_c",115): reasons.append("engine_temp_over_limit")
    if record.get("vibration_mm_s") is not None and record["vibration_mm_s"]>cfg.limits.get("vibration_mm_s",12): reasons.append("vibration_over_limit")
    if record.get("battery_v") is not None and record["battery_v"]<cfg.limits.get("battery_v_min",11.5): reasons.append("battery_low")
    return reasons
def dedupe(records):
    seen=set(); out=[]; dups=[]
    for r in records:
        k=(r.get("vehicle_id"), r.get("ts"))
        if k in seen: dups.append(r)
        else: seen.add(k); out.append(r)
    return out, dups
