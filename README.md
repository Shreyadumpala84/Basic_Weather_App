# Basic Weather App

## Project Description
The Basic Weather App is a Python-based application that fetches real-time weather information for a given city using the OpenWeatherMap API.

## Features
- Enter any city name.
- Display temperature in Celsius and Fahrenheit.
- Display humidity.
- Display weather conditions.
- Display wind speed.
- Handle invalid city names.
- Handle empty input.
- Handle network errors and invalid API keys.

## Technologies Used
- Python
- OpenWeatherMap API
- Requests
- Python-dotenv

## Project Files
- `Weather_app.py` – Main Python program.
- `.env` – Stores the API key.
- `.gitignore` – Prevents the API key file from being uploaded.
- `Screenshots/` – Contains project screenshots.

## How to Run
1. Install the required packages:
   `pip install requests python-dotenv`
2. Add your API key to the `.env` file:
   `API_KEY=your_actual_api_key`
3. Run the program:
   `python Weather_app.py`
4. Enter a city name to view its weather information.

## Security
The API key is stored in a local `.env` file and is not included in the public GitHub repository.

## Author
Shreya Dumpala

## Internship
Oasis Infobyte – Python Programming Internship
