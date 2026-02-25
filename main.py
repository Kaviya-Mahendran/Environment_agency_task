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

    # Fetch available measures for station
    measures = fetch_station_measures(STATION_ID)

    selected_parameters = set()

    for measure in measures:
        parameter_name = measure.get("parameter")
        period = measure.get("period")

        # Select only one instantaneous (900s) measure per parameter
        if (
            parameter_name in TARGET_PARAMETERS
            and period == 900
            and parameter_name not in selected_parameters
        ):

            selected_parameters.add(parameter_name)

            measure_id = measure["@id"].split("/")[-1]

            raw = fetch_readings(measure_id, limit=10)
            cleaned = transform_data(raw, STATION_ID)

            # Insert parameter dimension (unit stored automatically)
            unit = measure.get("unitName", "Unknown")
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