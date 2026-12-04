from dotenv import load_dotenv
import os
from weather_forecast import forecast
from location import get_coordinates

load_dotenv()
serpapi_key = os.getenv('SERPAPI_KEY')

def main():
    query = input('Enter location:\n')
    gps_coordinates = get_coordinates(serpapi_key, query)
    forecast(gps_coordinates['latitude'], gps_coordinates['longitude'])

if __name__ == '__main__':
    main()