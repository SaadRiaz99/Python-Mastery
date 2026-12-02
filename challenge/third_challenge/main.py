print("Project")
import uvicorn 
import os , httpx
import requests , json
from model import WeatherData 


api = "https://api.open-meteo.com/v1/forecast"


def get_weather_data(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m",
        "current_weather": True
    }
    response = requests.get(api, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def main(WeatherData: WeatherData):
    latitude = WeatherData.latitude
    longitude = WeatherData.longitude
    weather_data = get_weather_data(latitude, longitude)
    if weather_data:
        print("Weather Data:", json.dumps(weather_data, indent=4))
    else:
        print("Failed to retrieve weather data.")
    