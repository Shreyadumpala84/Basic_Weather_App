
import requests
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
API_KEY = os.getenv("API_KEY")


def get_weather():
    city = input("Enter city name: ").strip()

    if city == "":
        print("Please enter a city name")
        return

    if not API_KEY:
        print("API key not found. Check your .env file.")
        return

    # Create API URL
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            # Convert Celsius to Fahrenheit
            fahrenheit = (temperature * 9/5) + 32

            print("\n----- Weather Report -----")
            print("City:", data["name"])
            print(f"Temperature: {temperature} °C")
            print(f"Temperature: {fahrenheit:.2f} °F")
            print("Humidity:", humidity, "%")
            print("Condition:", condition)
            print("Wind Speed:", wind_speed, "m/s")

        elif response.status_code == 404:
            print("City not found. Please enter a valid city.")

        elif response.status_code == 401:
            print("Invalid API key. Please check your API key.")

        else:
            print("Unable to get weather data.")

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")


# Run the application
if __name__ == "__main__":
    get_weather()
