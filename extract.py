import requests

def fetch_readings(measure_id: str, limit: int = 10):
    url = f"https://environment.data.gov.uk/hydrology/id/measures/{measure_id}/readings"

    params = {
        "_limit": limit,
        "_sort": "-dateTime"
    }

    response = requests.get(url, params=params)

    print("DEBUG URL:", response.url)

    if response.status_code != 200:
        print("Response text:", response.text)
        raise Exception(f"API request failed with status {response.status_code}")

    data = response.json()

    if "items" not in data or not data["items"]:
        raise ValueError("API returned empty dataset")

    return data["items"]

def fetch_station_measures(station_id: str):
    url = f"https://environment.data.gov.uk/hydrology/id/stations/{station_id}"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Station request failed with status {response.status_code}")

    data = response.json()

    if "items" not in data or not data["items"]:
        raise ValueError("Station API returned empty dataset")

    station_data = data["items"][0]

    return station_data.get("measures", [])