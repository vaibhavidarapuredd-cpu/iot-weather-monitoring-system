
import csv
import random
import time
import os
from datetime import datetime

# CSV file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "Data")

os.makedirs(DATA_DIR, exist_ok=True)

CSV_FILE = os.path.join(DATA_DIR, "weather_data.csv")

# CSV columns
FIELDS = [
    "Timestamp",
    "Temperature_C",
    "Humidity_Percent",
    "Pressure_hPa",
    "Light",
    "Rain"
]

# Create CSV file if it doesn't exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)

print("IoT Weather Simulator Started!")
print("Generating new sensor readings every 5 seconds...")
print("Press Ctrl+C to stop.")

try:
    while True:

        temperature = round(random.uniform(22, 38), 2)
        humidity = round(random.uniform(35, 90), 2)
        pressure = round(random.uniform(995, 1025), 2)

        light = random.choice(["Bright", "Dim", "Dark"])

        rain = random.choices(
            ["Detected", "Not Detected"],
            weights=[30, 70]
        )[0]

        timestamp = datetime.now().strftime(
            "%Y-%m-%dT%H:%M:%S"
        )

        readings = [
            timestamp,
            temperature,
            humidity,
            pressure,
            light,
            rain
        ]

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(readings)

        print(
            f"Temperature: {temperature}°C | "
            f"Humidity: {humidity}% | "
            f"Pressure: {pressure} hPa | "
            f"Light: {light} | Rain: {rain}"
        )

        time.sleep(5)

except KeyboardInterrupt:
    print("\nWeather simulator stopped.")
