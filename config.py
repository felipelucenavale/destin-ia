import os
from dotenv import load_dotenv

load_dotenv()

openWeather_API_KEY = os.getenv("openWeather_API_KEY")
openWeather_API_URL = os.getenv("openWeather_API_URL")