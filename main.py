from extract import fetch_readings
from transform import transform_data
from load import (
    create_tables,
    insert_station,
    insert_parameter,
    insert_measurements
)

STATION_ID = "E64999A"

MEASURES = {
    "CONDUCTIVITY": {
        "measure_id": "E64999A-cond-i-subdaily-uS",
        "unit": "uS"
    },
    "DISSOLVED OXYGEN": {
        "measure_id": "E64999A-do-i-subdaily-mgL",
        "unit": "mg/L"
    }
}


def main():
    create_tables()

    all_cleaned_data = []

    for parameter_name, details in MEASURES.items():
        raw = fetch_readings(details["measure_id"], limit=10)

        cleaned = transform_data(raw, STATION_ID)

        # Insert parameter into dimension
        parameter_id = insert_parameter(
            parameter_name,
            details["unit"]
        )

        # Attach parameter_id to fact rows
        for row in cleaned:
            row["parameter_id"] = parameter_id

        all_cleaned_data.extend(cleaned)

    # Insert station dimension
    station_metadata = (
        STATION_ID,
        "HIPPER_PARK ROAD BRIDGE_E_202312",
        "River Hipper",
        53.234837,
        -1.437039
    )

    insert_station(station_metadata)

    # Insert fact data
    insert_measurements(all_cleaned_data)

    print("Pipeline executed successfully.")


if __name__ == "__main__":
    main()