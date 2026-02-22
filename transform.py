def clean_data(json_data):
    if not json_data or 'items' not in json_data:
        return None, []

    items = json_data['items']
    
    # 1. Extract Parent Info (taking info from the first record)
    # EA API structures vary; adjust keys based on your specific JSON
    station_id = "STATION_001" 
    station_name = "Hipper Park Road Bridge"
    station_info = (station_id, station_name)

    # 2. Clean and Filter Children
    cleaned_measurements = []
    for item in items:
        val = item.get('value')
        ts = item.get('dateTime')
        
        # Only keep if both exist (handle Nulls)
        if val is not None and ts is not None:
            # Prepare tuple for SQL: (station_id, value, timestamp)
            cleaned_measurements.append((station_id, val, ts))
    
    # 3. Sort by timestamp and take exactly 10
    cleaned_measurements.sort(key=lambda x: x[2], reverse=True)
    final_10 = cleaned_measurements[:10]

    return station_info, final_10