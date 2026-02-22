import requests

def fetch_measurements(station_id: str, parameter: str, limit: int = 10):
    base_url = f"https://environment.data.gov.uk/hydrology/id/stations/{station_id}/measures"

    params = {
        "parameter": parameter,
        "_limit": limit,
        "_sort": "-dateTime"
    }

    response = requests.get(base_url, params=params)

    if response.status_code != 200:
        raise Exception(f"API request failed with status {response.status_code}")

    data = response.json()

    if not data.get("items"):
        raise ValueError("API returned empty dataset")

    return data["items"]