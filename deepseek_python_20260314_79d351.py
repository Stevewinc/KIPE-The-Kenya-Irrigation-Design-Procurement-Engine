import requests
from datetime import datetime

def fetch_eto(lat, lon, date):
    """
    Fetch reference evapotranspiration from Open-Meteo (free, no API key).
    Returns ETo in mm/day or None if failed.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        'latitude': lat,
        'longitude': lon,
        'daily': 'et0_fao_evapotranspiration',
        'start_date': date,
        'end_date': date,
        'timezone': 'auto'
    }
    try:
        resp = requests.get(url, params=params, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        if 'daily' in data and 'et0_fao_evapotranspiration' in data['daily']:
            return data['daily']['et0_fao_evapotranspiration'][0]
    except Exception:
        return None
    return None