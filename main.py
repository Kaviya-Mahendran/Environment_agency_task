from extract import fetch_measurements
from transform import transform_data
from load import create_tables, insert_station, insert_measurements

STATION_ID = "HIPPER_PARK_ROAD_BRIDGE_E_202312"
print(STATION_ID)
PARAMETERS = ["dissolved-oxygen", "conductivity"]

def main():
    create_tables()

    all_cleaned_data = []

    for param in PARAMETERS:
        raw = fetch_measurements(STATION_ID, param)
        cleaned = transform_data(raw, STATION_ID)
        all_cleaned_data.extend(cleaned)

    # Insert dummy station metadata (since API endpoint differs)
    station_metadata = (
        STATION_ID,
        "Hipper Park Road Bridge",
        "Unknown River",
        0.0,
        0.0
    )

    insert_station(station_metadata)
    insert_measurements(all_cleaned_data)

    print("Pipeline executed successfully.")


if __name__ == "__main__":
    main()