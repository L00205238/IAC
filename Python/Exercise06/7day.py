import matplotlib.pyplot as plt
import numpy as np
import requests
import seaborn as sns

sns.set_style("darkgrid")

# Buncrana: ['55.136', '-7.457']
lat = "55.136"
lon = "-7.457"

current_url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={lat}&longitude={lon}"
    f"&current=temperature_2m,wind_speed_10m,precipitation"
)

current_data = requests.get(current_url, timeout=20).json()
print(f"Latitude: {current_data['latitude']}")
print(f"Longitude: {current_data['longitude']}")
print(f"Time: {current_data['current']['time']}")
print(f"Temperature: {current_data['current']['temperature_2m']} {current_data['current_units']['temperature_2m']}")
print(f"Wind speed: {current_data['current']['wind_speed_10m']} {current_data['current_units']['wind_speed_10m']}")
print(f"Precipitation: {current_data['current']['precipitation']} {current_data['current_units']['precipitation']}")

forecast_url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={lat}&longitude={lon}"
    f"&hourly=temperature_2m,wind_speed_10m,precipitation"
)

forecast_data = requests.get(forecast_url, timeout=20).json()

raw_times = forecast_data["hourly"]["time"]
times = [f"{s[:10]}   {s[11:]}" for s in raw_times]
temperatures = forecast_data["hourly"]["temperature_2m"]
wind = forecast_data["hourly"]["wind_speed_10m"]
precipitation = forecast_data["hourly"]["precipitation"]

plt.figure(figsize=(11, 5))
plt.plot(times, temperatures, label="Temperature (°C)")
plt.plot(times, wind, label="Wind speed (km/h)")
plt.plot(times, precipitation, label="Precipitation (mm)")
plt.title("7 day weather forecast, hourly plot — Buncrana")

tick_positions = np.arange(0, len(times), 12)  # every 12 hours
plt.xticks(tick_positions, [times[i] for i in tick_positions], rotation=90)

plt.tight_layout()
plt.legend()
plt.show()
