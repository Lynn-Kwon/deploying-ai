import os
import sys
import requests
from dotenv import load_dotenv


CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))


load_dotenv(os.path.join(SRC_DIR, ".env"), override=True)
load_dotenv(os.path.join(SRC_DIR, ".secrets"), override=True)


if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)


from utils.clients import get_client


client = get_client()


def weather_answer(city_name: str) -> str:
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {
        "name": city_name,
        "count": 1
    }

    geo_response = requests.get(geo_url, params=geo_params, timeout=10)
    geo_data = geo_response.json()

    if "results" not in geo_data or not geo_data["results"]:
        return f"Sorry, I couldn't find a city matching '{city_name}'."

    location = geo_data["results"][0]
    found_city = location["name"]
    country = location.get("country", "Unknown country")
    latitude = location["latitude"]
    longitude = location["longitude"]

    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }

    weather_response = requests.get(weather_url, params=weather_params, timeout=10)
    weather_data = weather_response.json()

    if "current_weather" not in weather_data:
        return f"Sorry, I couldn't get weather data for {found_city}."

    current = weather_data["current_weather"]

    raw_weather = f"""
Location: {found_city}, {country}
Temperature: {current.get('temperature')}°C
Wind Speed: {current.get('windspeed')} km/h
Weather Code: {current.get('weathercode')}
Time: {current.get('time')}
"""

    prompt = f"""
Answer the user's weather request using the API data below.
Do not return the raw data verbatim.
Write a short, friendly weather response.

API weather data:
{raw_weather}

User request:
What is the weather in {city_name}?
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt,
    )

    return response.output_text
