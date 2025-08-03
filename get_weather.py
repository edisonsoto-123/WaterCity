import requests
import csv
from datetime import datetime
import os

API_KEY = "fa11a2b9e65ce64d031a10e33fdb72a9"
CITY = "Yakutsk"
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

file_path = "clima-yakutsk-hoy.csv"
file_exists = os.path.isfile(file_path)

response = requests.get(URL)
data = response.json()

fieldnames = [
    'datetime', 'temp', 'feels_like', 'temp_min', 'temp_max',
    'humidity', 'pressure', 'wind_speed', 'clouds',
    'weather_main', 'weather_description', 'rain_1h', 'snow_1h'
]

with open(file_path, 'a', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    if not file_exists:
        writer.writeheader()

    writer.writerow({
        'datetime': datetime.now().isoformat(),
        'temp': data.get('main', {}).get('temp'),
        'feels_like': data.get('main', {}).get('feels_like'),
        'temp_min': data.get('main', {}).get('temp_min'),
        'temp_max': data.get('main', {}).get('temp_max'),
        'humidity': data.get('main', {}).get('humidity'),
        'pressure': data.get('main', {}).get('pressure'),
        'wind_speed': data.get('wind', {}).get('speed'),
        'clouds': data.get('clouds', {}).get('all'),
        'weather_main': data.get('weather', [{}])[0].get('main'),
        'weather_description': data.get('weather', [{}])[0].get('description'),
        'rain_1h': data.get('rain', {}).get('1h', 0),
        'snow_1h': data.get('snow', {}).get('1h', 0)
    })

print("Datos del clima guardados correctamente.")
