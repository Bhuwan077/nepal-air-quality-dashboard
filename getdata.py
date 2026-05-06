import requests
import pandas as pd

url = "https://api.openaq.org/v3/measurements"

params = {
    "location_id": 2151,   # Kathmandu station ID (example)
    "parameter": "pm25",
    "limit": 100
}

response = requests.get(url, params=params)
data = response.json()

records = []

# v3 structure is different
for item in data.get("results", []):
    records.append({
        "date": item.get("date", {}).get("utc"),
        "pm25": item.get("value")
    })

df = pd.DataFrame(records)

df.to_csv("data/aqi_kathmandu.csv", index=False)

print("DONE ✅ Rows:", len(df))