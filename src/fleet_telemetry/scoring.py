def score(features, cfg):
    w=cfg.weights
    s=(features["temp_ratio"]*w.get("temp",0.30)+features["vibration_ratio"]*w.get("vibration",0.25)+features["error_rate"]*w.get("error_rate",0.25)+features["age_ratio"]*w.get("age_hours",0.20))
    s=round(min(max(s,0.0),1.0),4)
    band="high" if s>=cfg.risk_thresholds["high"] else "watch" if s>=cfg.risk_thresholds["watch"] else "normal"
    drivers=sorted([("temperature",features["temp_ratio"]),("vibration",features["vibration_ratio"]),("errors",features["error_rate"]),("age",features["age_ratio"])],key=lambda x:-x[1])
    return {"vehicle_id":features["vehicle_id"],"risk_score":s,"band":band,"top_driver":drivers[0][0],"drivers":[d[0] for d in drivers]}
