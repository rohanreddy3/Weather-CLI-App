import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

response = requests.get(
    "https://api.openweathermap.org/data/2.5/weather",
    params={
        "q": "Hyderabad",
        "appid": API_KEY,
        "units": "metric"
    }
)

print(response.status_code)    # 200
print(response.json())         # huge JSON — look at the structure