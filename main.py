from extract import fetch_readings
from transform import transform_data
from load import create_tables, insert_station, insert_measurements

STATION_ID = "E64999A"

MEASURES = {
    "CONDUCTIVITY": "E64999A-cond-i-subdaily-uS",
    "DISSOLVED OXYGEN": "E64999A-do-i-subdaily-mgL"
}

def main():
    create_tables()

    all_cleaned_data = []

    for parameter, measure_id in MEASURES.items():
        raw = fetch_readings(measure_id, limit=10)
        cleaned = transform_data(raw, STATION_ID, parameter)
        all_cleaned_data.extend(cleaned)

    station_metadata = (
        STATION_ID,
        "HIPPER_PARK ROAD BRIDGE_E_202312",
        "River Hipper",
        53.234837,
        -1.437039
    )

    insert_station(station_metadata)
    insert_measurements(all_cleaned_data)

    print("Pipeline executed successfully.")


if __name__ == "__main__":
    main()