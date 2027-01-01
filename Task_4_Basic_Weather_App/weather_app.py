import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather():

    print("\n===== BASIC WEATHER APP =====")

    if not API_KEY:
        print("Error: API key not found. Check your .env file.")
        return

    city = input("Enter city name: ").strip()

    if not city:
        print("Error: City name cannot be empty.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("Error: City not found.")
            return

        if response.status_code == 401:
            print("Error: Invalid API key.")
            return

        response.raise_for_status()

        data = response.json()

        temperature_c = data["main"]["temp"]
        temperature_f = (temperature_c * 9/5) + 32
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n===== WEATHER REPORT =====")
        print("City:", data["name"])
        print(f"Temperature: {temperature_c:.1f} °C")
        print(f"Temperature: {temperature_f:.1f} °F")
        print("Humidity:", humidity, "%")
        print("Weather:", description.title())
        print("Wind Speed:", wind_speed, "m/s")

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("Error: Check your internet connection.")

    except requests.exceptions.RequestException:
        print("Error: Unable to fetch weather information.")

    except (KeyError, ValueError):
        print("Error: Invalid weather data received.")


if __name__ == "__main__":
    get_weather()