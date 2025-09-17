import os
import sys
import json
import datetime as dt
import requests

def fetch_weather(lat: str, lon: str, timezone: str) -> dict:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&hourly=temperature_2m,wind_speed_10m,precipitation"
        f"&timezone={timezone}"
    )
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    data = r.json()
    # validação mínima
    if "hourly" not in data or "time" not in data["hourly"]:
        raise ValueError("Formato inesperado da API Open-Meteo")
    return {
        "collected_at": dt.datetime.utcnow().isoformat(),
        "source": "open-meteo",
        "payload": data,
    }

def main():
    lat = os.getenv("LATITUDE", "-3.7167")
    lon = os.getenv("LONGITUDE", "-38.5")
    tz  = os.getenv("TIMEZONE", "America/Fortaleza")
    record = fetch_weather(lat, lon, tz)
    # sai em STDOUT para poder “pipear” pro loader
    json.dump(record, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
    