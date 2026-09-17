### Libraries/Packages ###
import os
import argparse
import requests
from dotenv import load_dotenv

load_dotenv("key.env") # Environment variable for the API key.


### Functions/Methods ###
def get_weather(city):
    KEY = os.getenv("WEATHER_API_KEY")
    URL = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={KEY}&units=metric"
    
    try:
        response = requests.get(URL)
        data = response.json()
        
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            print(f"[WEATHERAPI] {city.title()}: {temp}°C, {desc}")
        else:
            print(f"[WEATHERAPI] Error: City '{city}' not found.")
    
    except Exception as e:
        print(f"[WEATHERAPI] Error: {e}")


### Core ###
def main():
    parser = argparse.ArgumentParser(description="Get current weather information for a specified city.")
    parser.add_argument("city", type=str, help="Name of the city to get weather information for.")
    args = parser.parse_args()
    
    get_weather(args.city)


### Execute the Program ###
if __name__ == "__main__":
    main()


"""
~ Notes ~
• API Key is generated from OpenWeatherMap.
• Input the City's name through the cmd along with running the script [no autorunning].
"""
