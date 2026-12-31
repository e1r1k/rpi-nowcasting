from datetime import datetime, timezone
 
import requests
 
URL = "https://api.met.no/weatherapi/nowcast/2.0/complete"
# Required: identify your app and give contact info (change this)
HEADERS = {"User-Agent": "https://github.com/e1r1k/rpi-nowcasting, eirik.pedersen@proton.me"}
STEP_MINUTES = 5
 
 
def fetch(lat, lon):
    params = {"lat": round(lat, 4), "lon": round(lon, 4)}
    r = requests.get(URL, params=params, headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()
 
 
def get_nowcast():
    """Return precipitation rates (mm/h) for future timesteps only."""
    props = fetch(60.381170, 5.331984)["properties"]
    now = datetime.now(timezone.utc)
 
    series = []
    for step in props["timeseries"]:
        time = datetime.fromisoformat(step["time"].replace("Z", "+00:00"))
        if time <= now:
            continue
        details = step["data"]["instant"]["details"]
        series.append(details.get("precipitation_rate"))  # None = no data
 
    return series
 
 
def find_showers(series, threshold=0.0):
    showers = []
    current = None
 
    for i, rate in enumerate(series):
        if rate is None or rate <= threshold:
            current = None
            continue
        if current is None:
            current = {"start": i, "duration_min": 0, "peak_mm_h": 0.0, "total_mm": 0.0}
            showers.append(current)
        current["duration_min"] += STEP_MINUTES
        current["peak_mm_h"] = max(current["peak_mm_h"], rate)
        current["total_mm"] += rate * STEP_MINUTES / 60
 
    return showers
 
 
if __name__ == "__main__":
    series = get_nowcast()
 
    if all(rate is None for rate in series):
        print("No precipitation data available")
    else:
        for shower in find_showers(series):
            print(shower)
 
