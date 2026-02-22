import requests

def fetch_data():
    # Example URL for EA Hydrology API
    url = "https://environment.data.gov.uk/hydrology/id/measures/distance-9500-level-stage-i-15_min-m/readings?_limit=20"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Check for HTTP errors
        return response.json()
    except Exception as e:
        print(f"Extraction Error: {e}")
        return None