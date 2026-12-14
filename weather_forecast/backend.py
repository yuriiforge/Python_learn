import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY", "")


def get_data(place, forecast_days=1):
    url = "http://api.openweathermap.org/data/2.5/forecast"
    params = {"q": place, "appid": API_KEY, "units": "metric"}
    response = requests.get(url, params=params, timeout=10)
    data = response.json()
    if "list" not in data:
        raise ValueError(data.get("message", "Unknown error from the weather service"))
    nr_values = 8 * forecast_days
    filtered_data = data["list"][:nr_values]
    return filtered_data


if __name__ == "__main__":
    print(get_data(place="Tokyo", forecast_days=3))
