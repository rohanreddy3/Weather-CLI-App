import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

def get_weather(city):
    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=5
        )

        if response.status_code == 200:
            data = response.json()

            print(f"\n{'='*35}")
            print(f"  {data['name']}, {data['sys']['country']}")
            print(f"{'='*35}")
            print(f"  Temp      : {data['main']['temp']}°C")
            print(f"  Feels like: {data['main']['feels_like']}°C")
            print(f"  Humidity  : {data['main']['humidity']}%")
            print(f"  Condition : {data['weather'][0]['description']}")
            print(f"  Wind      : {data['wind']['speed']} m/s")
            print(f"{'='*35}")

        elif response.status_code == 401:
            print("Invalid API key")
        elif response.status_code == 404:
            print(f"City '{city}' not found")
        else:
            print(f"Error: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("No internet connection")
    except requests.exceptions.Timeout:
        print("Request timed out")
    except Exception as e:
        print(f"Unexpected error: {e}")

city = input("Enter city name: ")
get_weather(city)
