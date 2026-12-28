import requests
 
URL = "https://api.met.no/weatherapi/nowcast/2.0/complete"
# Required: identify your app and give contact info (change this)
HEADERS = {"User-Agent": "rpi-nowcasting-project/1.0 eirik.pedersen@proton.me"}
 
 
def get_nowcast(lat, lon):
    params = {"lat": round(lat, 4), "lon": round(lon, 4)}
    r = requests.get(URL, params=params, headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.json()
 
 
if __name__ == "__main__":
    props = get_nowcast(59.9333, 10.7166)["properties"]  
 
    print("Updated:", props["meta"]["updated_at"])
    print("Radar coverage:", props["meta"].get("radar_coverage"))
 
    for step in props["timeseries"]:
        details = step["data"]["instant"]["details"]

        print(
            step["time"],
            "rain mm/h:", details.get("precipitation_rate"),
            "temp C:", details.get("air_temperature"),
            "wind m/s:", details.get("wind_speed"),
        )
