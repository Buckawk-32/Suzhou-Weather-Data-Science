import json
from typing import Final

import openmeteo_requests
import pandas as pd
import requests
import requests_cache
from retry_requests import retry


# def createWriteableStruct(response):
#     dictionary = {
#         "latitude" : response.Latitude(),
#         "longitude" : response.Longitude(),
#         "elevation" : response.Elevation(),
#         "locationID" : response.LocationId(),
#     } 
#
#     jsonString = json.dumps(dictionary)
#
#     return jsonString 
#
#
# cacheSession = requests_cache.CachedSession(".cache", expire_after=3600)
# retrySession = retry(cacheSession, retries=5, backoff_factor=0.2)
# openmeteo = openmeteo_requests.Client(retrySession)
#
# url = ""
# params = {
#     "latitude": 52.52,
#     "longitude": 13.41,
#     "hourly": ["pm10", "pm2_5"],
# }
#
# responses = openmeteo.weather_api(url, params)
#
# response = responses[0]
#
# with open("../logs/FlightAPI.txt", "a+") as file:
#     file.write(createWriteableStruct(response))
#
#
# hourly = response.Hourly()
# hourly10PM = hourly.Variables(0).ValuesAsNumpy()
# hourly2PM5PM = hourly.Variables(1).ValuesAsNumpy()
#
# hourlyData = {
#     "date" : pd.date_range(
#         start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
#         end = pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
#         freq = pd.Timedelta(seconds = hourly.Interval()),
#         inclusive="left"
#     )
# }
#
# hourlyData["pm10"] = hourly10PM
# hourlyData["pm2_5"] = hourly2PM5PM 
#
# hourlyDataFrame = pd.DataFrame(data=hourlyData)
# print("\n    Hourly Data\n", hourlyDataFrame)




class DataFetcher:
    
    URLS : Final = {
        "airQuality" : "https://air-quality-api.open-meteo.com/v1/air-quality",
        "weatherForecast" : "https://api.open-meteo.com/v1/forecast"
    }

    PARAMS : Final = {
        "AirQualityParams" : {
            "latitude": 52.52,
            "longitude": 13.41,
            "hourly": ["pm10", "pm2_5"],
        },

        "WeatherForecastParams" : {
            "latitude": 52.52,
            "longitude": 13.41,
            "hourly": "temperature_2m",
            "forecast_days": 7,
            "models": "cma_grapes_global"
        }
    }

    def __init__(self, id: int, apiKeys: dict, pathToLog: str, pathToCSV: str):
        self.id = id

        self.APIKEYS = apiKeys
        self.PATH_TO_LOG = pathToLog
        self.PATH_TO_CSV = pathToCSV


    def curlData(self):
        pass



    def __createWritableDict(self, response):
        jsonString = json.dumps(response)

        return jsonString


    def writeToLogs(self, response):
        with open(f"{self.PATH_TO_LOG}.txt", "+a") as file:
            file.write(self.__createWritableDict(response)) 


    def toString(self):
        return f"""
    ID: {self.id}

    Urls To Fetch:
        {self.URLS}

    Params To Use:
        {self.PARAMS}
"""

