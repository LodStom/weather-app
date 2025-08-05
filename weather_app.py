import requests
from dotenv import load_dotenv
import os

load_dotenv()  # Load variables from .env file

api_key = os.getenv("API_KEY")  # Get the API key

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    # Fetch and display weather for a city.
    params ={
    "q": city,
    "appid": api_key,
    "units": "metric" # Celsius
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        description = data["weather"][0]["description"].capitalize()
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        print(f"\n📍 Weather in {city_name}, {country}:")
        print(f"🌡️ Temperature: {temp}°C (Feels like {feels_like}°C)")
        print(f"☁️ Condition: {description}")
        print(f"💧 Humidity: {humidity}%")
    else:
        print("❌ City not found or API error.")

def main():
    print("🌦️ Weather App")
    while True:
        city = input("\nEnter city name (or type: 'exit' -> to quit): ").strip()
        if city.lower() == "exit":
          print("👋 Goodbye!")
          break
        get_weather(city)

if __name__ == "__main__":
    main()


