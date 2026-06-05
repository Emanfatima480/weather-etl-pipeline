import requests
import os
from dotenv import load_dotenv
load_dotenv()

def extract_weather(city="Karachi"):
    if city is None:
        print("Error: Please provide a city name!")
        return None
    api_key=os.getenv("API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    print(f"Extracting weather data for{city}....")
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Data extracted successfully!")
        # api rawdata
        # print(data)
        return data
    else:
        print(f"Error:{response.status_code}-{response.text}")
        return None