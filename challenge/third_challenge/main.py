
import requests


GEOCODING_API = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_API = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = 10


def search_cities(city_name):
    city_name = city_name.strip()
    if not city_name:
        return None, "Please enter a city name."

    try:
        response = requests.get(
            GEOCODING_API,
            params={"name": city_name, "count": 5, "language": "en", "format": "json"},
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        return None, "The city search timed out."
    except requests.exceptions.ConnectionError:
        return None, "Could not connect to the weather service."
    except requests.exceptions.HTTPError as error:
        return None, f"The city search failed (HTTP {error.response.status_code})."
    except requests.exceptions.JSONDecodeError:
        return None, "The city search returned invalid data."
    except requests.exceptions.RequestException as error:
        return None, f"The city search failed: {error}"

    results = data.get("results")
    if not isinstance(results, list):
        return None, "The city search returned missing or invalid results."

    cities = []
    for result in results:
        if not isinstance(result, dict):
            continue

        name = result.get("name")
        country = result.get("country", "")
        latitude = result.get("latitude")
        longitude = result.get("longitude")
        if (
            not isinstance(name, str)
            or not isinstance(latitude, (int, float))
            or not isinstance(longitude, (int, float))
        ):
            continue

        cities.append({
            "name": name,
            "country": country if isinstance(country, str) else "",
            "latitude": latitude,
            "longitude": longitude,
        })

    if not cities:
        return None, "No matching cities were found."
    return cities, None


def get_forecast(latitude, longitude):
    try:
        response = requests.get(
            FORECAST_API,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
                "daily": "temperature_2m_max,temperature_2m_min",
                "timezone": "auto",
            },
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.Timeout:
        return None, "The forecast request timed out."
    except requests.exceptions.ConnectionError:
        return None, "Could not connect to the weather service."
    except requests.exceptions.HTTPError as error:
        return None, f"The forecast request failed (HTTP {error.response.status_code})."
    except requests.exceptions.JSONDecodeError:
        return None, "The forecast returned invalid data."
    except requests.exceptions.RequestException as error:
        return None, f"The forecast request failed: {error}"

    current = data.get("current")
    daily = data.get("daily")
    if not isinstance(current, dict) or not isinstance(daily, dict):
        return None, "The forecast response is missing required weather data."

    required_current = (
        "temperature_2m",
        "relative_humidity_2m",
        "wind_speed_10m",
        "weather_code",
    )
    required_daily = ("temperature_2m_max", "temperature_2m_min")
    if any(field not in current for field in required_current):
        return None, "The forecast response is missing current weather fields."
    if any(
        not isinstance(daily.get(field), list) or not daily[field]
        for field in required_daily
    ):
        return None, "The forecast response is missing daily temperatures."

    return {
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "weather_code": current["weather_code"],
        "high": daily["temperature_2m_max"][0],
        "low": daily["temperature_2m_min"][0],
    }, None


def main():
    print("Weather API Explorer")

    while True:
        city_name = input("\nEnter a city name (or 'quit' to exit): ").strip()
        if city_name.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        cities, error = search_cities(city_name)
        if error:
            print(error)
            continue

        print("\nMatching cities:")
        for index, city in enumerate(cities, start=1):
            country = f", {city['country']}" if city["country"] else ""
            print(f"{index}. {city['name']}{country}")

        selection = input("Choose a city number: ").strip()
        if not selection.isdigit():
            print("Please enter a valid city number.")
            continue

        selected_index = int(selection) - 1
        if selected_index < 0 or selected_index >= len(cities):
            print("That city selection does not exist.")
            continue

        city = cities[selected_index]
        forecast, forecast_error = get_forecast(
            city["latitude"], city["longitude"]
        )
        if forecast_error:
            print(forecast_error)
            continue

        country = f", {city['country']}" if city["country"] else ""
        print(f"\nWeather for {city['name']}{country}")
        print(f"Current temperature: {forecast['temperature']} °C")
        print(f"Humidity: {forecast['humidity']}%")
        print(f"Wind speed: {forecast['wind_speed']} km/h")
        print(f"Today's high: {forecast['high']} °C")
        print(f"Today's low: {forecast['low']} °C")


if __name__ == "__main__":
    main()
