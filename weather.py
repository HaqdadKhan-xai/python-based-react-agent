import difflib

import requests


def get_weather(city):
    """Weather tool: temperature of a city in Pakistan, from the Open-Meteo API."""
    city = str(city).strip()
    try:
        # Step 1: city name -> coordinates (geocoding API)
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 20}, timeout=20,
        ).json()
        # Only cities in Pakistan
        results = [r for r in geo.get("results", [])
                   if r.get("country") == "Pakistan"]
        if not results:
            return {"status": "error", "error_type": "city_not_found",
                    "message": f"City '{city}' was not found"}

        # Pick the closest matching name; prefer Pakistan on a tie.
        best = max(results, key=lambda r: difflib.SequenceMatcher(
            None, city.lower(), r["name"].lower()).ratio())
        sim = difflib.SequenceMatcher(None, city.lower(), best["name"].lower()).ratio()
        if sim < 0.8:
            result = {"status": "error", "error_type": "city_not_found",
                      "message": f"City '{city}' was not found"}
            if sim >= 0.55:
                result["suggestion"] = best["name"]
            return result

        # Step 2: coordinates -> current temperature (forecast API)
        w = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": best["latitude"], "longitude": best["longitude"],
                    "current": "temperature_2m", "timezone": "auto"},
            timeout=20,
        ).json()
        temp = w["current"]["temperature_2m"]
        return {"status": "success",
                "result": f"The current temperature in {best['name']} is {temp}°C"}
    except requests.exceptions.RequestException:
        return {"status": "error", "error_type": "network",
                "message": "No response from the weather API (timeout)"}
