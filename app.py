import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

# ─── Fetch ───────────────────────────────────────
def fetch_weather(city):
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
            return response.json()
        elif response.status_code == 401:
            print("Invalid API key — check your .env file")
        elif response.status_code == 404:
            print(f"City '{city}' not found")
        else:
            print(f"Error: {response.status_code}")
        return None

    except requests.exceptions.ConnectionError:
        print("No internet connection")
        return None
    except requests.exceptions.Timeout:
        print("Request timed out")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# ─── Display ─────────────────────────────────────
def display_weather(data):
    city        = data["name"]
    country     = data["sys"]["country"]
    temp        = data["main"]["temp"]
    feels_like  = data["main"]["feels_like"]
    humidity    = data["main"]["humidity"]
    condition   = data["weather"][0]["description"]
    wind_speed  = data["wind"]["speed"]

    print(f"\n{'='*38}")
    print(f"   {city}, {country}")
    print(f"{'='*38}")
    print(f"   Temp       : {temp}°C")
    print(f"   Feels like : {feels_like}°C")
    print(f"   Humidity   : {humidity}%")
    print(f"   Condition  : {condition}")
    print(f"   Wind       : {wind_speed} m/s")
    print(f"{'='*38}")

# ─── Save ────────────────────────────────────────
def save_weather(data):
    city = data["name"]
    result = {
        "city"      : city,
        "country"   : data["sys"]["country"],
        "temp"      : data["main"]["temp"],
        "humidity"  : data["main"]["humidity"],
        "condition" : data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"]
    }
    filename = f"{city.lower()}_weather.json"
    with open(filename, "w") as f:
        json.dump(result, f, indent=4)
    print(f"\n   Saved to {filename}")

# ─── Compare ─────────────────────────────────────
def compare_cities(city1, city2):
    data1 = fetch_weather(city1)
    data2 = fetch_weather(city2)

    if not data1 or not data2:
        return

    print(f"\n{'='*38}")
    print(f"   COMPARISON")
    print(f"{'='*38}")
    print(f"   {'City':<15} {'Temp':>6} {'Humidity':>10}")
    print(f"   {'-'*35}")
    print(f"   {data1['name']:<15} {data1['main']['temp']:>5}°C {data1['main']['humidity']:>9}%")
    print(f"   {data2['name']:<15} {data2['main']['temp']:>5}°C {data2['main']['humidity']:>9}%")
    print(f"{'='*38}")

    if data1["main"]["temp"] > data2["main"]["temp"]:
        print(f"   {data1['name']} is hotter")
    else:
        print(f"   {data2['name']} is hotter")

# ─── Main Menu ───────────────────────────────────
def main():
    print("\n=== Weather CLI App ===")

    while True:
        print("\n1. Get weather for a city")
        print("2. Compare two cities")
        print("3. Quit")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            city = input("Enter city: ").strip()
            data = fetch_weather(city)
            if data:
                display_weather(data)
                save = input("\nSave to file? (y/n): ").strip().lower()
                if save == "y":
                    save_weather(data)

        elif choice == "2":
            city1 = input("Enter first city: ").strip()
            city2 = input("Enter second city: ").strip()
            compare_cities(city1, city2)

        elif choice == "3":
            print("Bye!")
            break

        else:
            print("Invalid choice — enter 1, 2 or 3")

main()