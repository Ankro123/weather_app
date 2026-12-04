import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry
from plot_graph import plot

def forecast(latitude, longitude):
    cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
    retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
    openmeteo = openmeteo_requests.Client(session = retry_session) #type:ignore

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude":latitude,
        "longitude":longitude,
        "hourly":'temperature_2m',
        "timezone":'auto'
    }
    try:
        responses = openmeteo.weather_api(url, params)
    except Exception as e:
        print(f'error has occured: {e}')
        exit()
        
    response = responses[0]

    print(f"Coordinates: {abs(response.Latitude())}°{'S' if response.Latitude() < 0 else 'N'} {abs(response.Longitude())}°{'W' if response.Longitude() < 0 else 'E'}")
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

    plot(hourly_data['date'], hourly_data['temperature_2m'], 'Date & Time','Temperature (°C)', 'Hourly Temperature Forecast')
    