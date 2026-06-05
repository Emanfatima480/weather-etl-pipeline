import requests
import os
from dotenv import load_dotenv
load_dotenv()

def extract_weather(city="Karachi"):
    api_key=os.getenv("API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=251a9968448bd6a52d8e40ac2b0669ee&units=metric"

    print(f"Extracting weather data for{city}....")
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Data extracted successfully!")
        return data
    else:
        print(f"Error:{response.status_code}-{response.text}")
        return None