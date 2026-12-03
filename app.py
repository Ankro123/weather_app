import openmeteo_requests
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import requests_cache
from retry_requests import retry

cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session = retry_session) #type:ignore

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude":52.52,
    "longitude":13.419,
    "hourly":'temperature_2m',
    "timezone":'Europe/Berlin'
}

responses = openmeteo.weather_api(url, params)

response = responses[0]

print(f"Latitude = {response.Latitude()}\nLongitude = {response.Longitude()}")
print(f"Elevation = {response.Elevation()}")
print(f"Timezone = {response.Timezone()}")
print(f"Timezone_Abbreviation = {response.TimezoneAbbreviation()}")

hourly = response.Hourly()
hourly_temperature_2m = hourly.Variables(0).ValuesAsNumpy() #type:ignore

hourly_data = { 
    'date': pd.date_range(
        start= pd.to_datetime(hourly.Time(), unit='s', utc=True), #type:ignore
        end= pd.to_datetime(hourly.TimeEnd(), unit='s', utc=True), #type:ignore
        freq= pd.Timedelta(seconds= hourly.Interval()), #type:ignore
        inclusive='left'
    )
}

hourly_data["temperature_2m"] = hourly_temperature_2m #type:ignore

plt.figure(figsize=(15, 6))

plt.plot(
    hourly_data['date'],
    hourly_data['temperature_2m'],
    marker='o',
    markersize=3,
    linewidth=1.5,
    label='Temp'
)

plt.title("Hourly Temperature Forecast", fontsize=16)
plt.xlabel("Date & Time", fontsize=12)
plt.ylabel("Temperature (°C)", fontsize=12)

plt.gca().xaxis.set_major_locator(
    mdates.HourLocator(interval=6)
)

plt.gca().xaxis.set_major_formatter(
    mdates.DateFormatter('%d %b %H:%M')
)

plt.xticks(rotation=45)

plt.grid(which='major', alpha=0.5)
plt.minorticks_on()
plt.grid(which='minor', alpha=0.15)

plt.legend()
plt.tight_layout()
plt.show()