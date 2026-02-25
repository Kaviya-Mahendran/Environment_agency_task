from extract import fetch_readings, fetch_station_measures
from transform import transform_data
from load import (
    create_tables,
    insert_station,
    insert_parameter,
    insert_measurements
)

STATION_ID = "E64999A"

TARGET_PARAMETERS = ["DISSOLVED OXYGEN", "CONDUCTIVITY"]


def main():
    create_tables()

    all_cleaned_data = []

    measures = fetch_station_measures(STATION_ID)

    for measure in measures:
        parameter_name = measure.get("parameter")
        period = measure.get("period")

        # Only select instantaneous readings (900 seconds)
        if parameter_name in TARGET_PARAMETERS and period == 900:

            measure_id = measure["@id"].split("/")[-1]
            unit = measure.get("unitName", "Unknown")

            raw = fetch_readings(measure_id, limit=10)
            cleaned = transform_data(raw, STATION_ID)

            parameter_id = insert_parameter(parameter_name, unit)

            for row in cleaned:
                row["parameter_id"] = parameter_id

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