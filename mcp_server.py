import requests
from config import openWeather_API_KEY, openWeather_API_URL

def weather_get_forecast(city: str):
    params = {
        "q": city,
        "appid": openWeather_API_KEY,
        "units": "metric",
        "lang": "pt_br"
    }

    r = requests.get(openWeather_API_URL, params=params)
    r.raise_for_status()
    data = r.json()

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "description": data["weather"][0]["description"]
    }


# teste manual
if __name__ == "__main__":
    print(weather_get_forecast("São Paulo"))