from datetime import datetime

def transform_data(raw_data, station_id, parameter_name):
    cleaned = []

    for item in raw_data:
        timestamp = item.get("dateTime")
        value = item.get("value")

        if not timestamp or value is None:
            continue

        try:
            value = float(value)
        except ValueError:
            continue

        timestamp_iso = datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        ).isoformat()

        cleaned.append({
            "station_id": station_id,
            "parameter": parameter_name,
            "value": value,
            "unit": item.get("unit"),
            "timestamp": timestamp_iso
        })

    cleaned.sort(key=lambda x: x["timestamp"], reverse=True)

    return cleaned[:10]