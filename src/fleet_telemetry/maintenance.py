def maintenance_window(scored, cfg):
    if scored["band"]=="high": return {"vehicle_id":scored["vehicle_id"],"window_hours":cfg.maintenance.get("high_risk_window_hours",72),"priority":"urgent"}
    if scored["band"]=="watch": return {"vehicle_id":scored["vehicle_id"],"window_hours":cfg.maintenance.get("watch_window_hours",168),"priority":"planned"}
    return {"vehicle_id":scored["vehicle_id"],"window_hours":None,"priority":"routine"}
