def build_features(record):
    return {"vehicle_id":record["vehicle_id"],"temp_ratio":round(record["engine_temp_c"]/115.0,4),"vibration_ratio":round(record["vibration_mm_s"]/12.0,4),"error_rate":round(min(record["error_count"]/10.0,1.0),4),"age_ratio":round(min(record["operating_hours"]/10000.0,1.0),4),"operating_hours":record["operating_hours"]}
