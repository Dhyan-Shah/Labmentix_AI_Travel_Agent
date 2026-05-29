"""
tools/weather_tool.py — LangChain tool for fetching weather forecasts.
Uses Open-Meteo API (free, no API key required).
"""

import requests
from langchain.tools import tool

WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

CITY_COORDINATES = {
    "Goa":       (15.2993, 74.1240),
    "Mumbai":    (19.0760, 72.8777),
    "Delhi":     (28.6139, 77.2090),
    "Jaipur":    (26.9124, 75.7873),
    "Manali":    (32.2396, 77.1887),
    "Bangalore": (12.9716, 77.5946),
    "Kolkata":   (22.5726, 88.3639),
    "Chennai":   (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4867),
    "Agra":      (27.1767, 78.0081),
}


@tool
def get_weather(city: str) -> str:
    """
    Fetch the current weather forecast for a given city.

    Input: city name as a string, e.g. "Goa" or "Delhi"
    Returns temperature, weather condition, wind speed for next 3 days.

    Use this tool to advise the traveler about what to pack
    or whether conditions are suitable for outdoor activities.
    """
    try:
        city_clean = city.strip().title()

        coords = CITY_COORDINATES.get(city_clean)
        if not coords:
            available = ", ".join(sorted(CITY_COORDINATES.keys()))
            return (
                f"No coordinates found for '{city_clean}'.\n"
                f"Supported cities: {available}"
            )

        lat, lon = coords

        params = {
            "latitude":        lat,
            "longitude":       lon,
            "daily":           "temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max",
            "current_weather": True,
            "timezone":        "Asia/Kolkata",
            "forecast_days":   3,
        }

        resp = requests.get(WEATHER_API_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        cw        = data["current_weather"]
        cur_temp  = cw["temperature"]
        cur_wind  = cw["windspeed"]
        condition = _weather_code(cw["weathercode"])

        daily = data["daily"]
        dates = daily["time"]
        t_max = daily["temperature_2m_max"]
        t_min = daily["temperature_2m_min"]
        rain  = daily["precipitation_sum"]
        wind  = daily["windspeed_10m_max"]

        forecast_lines = []
        for i in range(len(dates)):
            forecast_lines.append(
                f"  📅 {dates[i]}: {t_min[i]}°C – {t_max[i]}°C | "
                f"Rain: {rain[i]}mm | Wind: {wind[i]} km/h"
            )

        tip = _packing_tip(cur_temp, rain[0] if rain else 0)

        return (
            f"🌤 Weather in {city_clean}:\n\n"
            f"  Right now: {cur_temp}°C, {condition}, Wind: {cur_wind} km/h\n\n"
            f"3-Day Forecast:\n"
            + "\n".join(forecast_lines)
            + f"\n\n💼 Packing tip: {tip}"
        )

    except requests.exceptions.RequestException as e:
        return f"Could not fetch weather data (network error): {str(e)}"
    except Exception as e:
        return f"Error fetching weather: {str(e)}"


def _weather_code(code: int) -> str:
    codes = {
        0:  "Clear sky",
        1:  "Mainly clear",
        2:  "Partly cloudy",
        3:  "Overcast",
        45: "Foggy",
        48: "Icy fog",
        51: "Light drizzle",
        53: "Drizzle",
        55: "Heavy drizzle",
        61: "Light rain",
        63: "Rain",
        65: "Heavy rain",
        71: "Light snow",
        73: "Snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Heavy showers",
        82: "Violent showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
    }
    return codes.get(code, f"Code {code}")


def _packing_tip(temp: float, rain: float) -> str:
    tips = []
    if temp > 32:
        tips.append("light cotton clothes, sunscreen, sunglasses")
    elif temp > 20:
        tips.append("comfortable casuals, a light jacket for evenings")
    else:
        tips.append("warm layers, woolen jacket")
    if rain > 5:
        tips.append("umbrella or raincoat")
    return "Pack " + " and ".join(tips) + "."