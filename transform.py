from datetime import datetime

def transform_data(raw_data, station_id):
    cleaned = []

    for item in raw_data:
        timestamp = item.get("dateTime")
        value = item.get("value")
        parameter = item.get("parameter")
        unit = item.get("unit")

        if not timestamp or value is None:
            continue

        try:
            value = float(value)
        except ValueError:
            continue

        # Convert timestamp to ISO format
        timestamp_iso = datetime.fromisoformat(timestamp.replace("Z", "+00:00")).isoformat()

        cleaned.append({
            "station_id": station_id,
            "parameter": parameter,
            "value": value,
            "unit": unit,
            "timestamp": timestamp_iso
        })

    # Validate ordering (descending)
    cleaned.sort(key=lambda x: x["timestamp"], reverse=True)

    # Ensure only 10 records
    return cleaned[:10]