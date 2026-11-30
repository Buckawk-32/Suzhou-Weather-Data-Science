import json

import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry


def createWriteableStruct(responseDict: dict):
    jsonString = json.dumps(responseDict)

    return jsonString 


cacheSession = requests_cache.CachedSession(".cache", expire_after=3600)
retrySession = retry(cacheSession, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(retrySession)  # ty: ignore[invalid-argument-type]


urls = [
    "https://air-quality-api.open-meteo.com/v1/air-quality",
    "https://api.open-meteo.com/v1/forecast",
    "https://historical-forecast-api.open-meteo.com/v1/forecast",
]

params = {
    "AirQualityParams" : {
        "latitude": 31.3,
        "longitude": 120.59,
        "hourly": [
            "pm10",
            "pm2_5",
            "carbon_monoxide",
            "carbon_dioxide",
            "aerosol_optical_depth",
            "dust",
            "uv_index",
            "uv_index_clear_sky",
            "methane",
            "nitrogen_dioxide",
            "sulphur_dioxide",
            "ozone",
            "total_elementary_carbon",
            "residential_elementary_carbon",
        ],
        "current": [
            "uv_index_clear_sky",
            "uv_index",
            "dust",
            "ozone",
            "sulphur_dioxide",
            "nitrogen_dioxide",
            "carbon_monoxide",
            "pm2_5",
            "pm10",
        ],
        "timezone": "auto",
        "forecast_days": 7,
        "domains": "cams_global",
        "forecast_hours": 24,
        "past_hours": 24,
    },

    "WeatherForecastParams" : {
        "latitude": 31.3,
        "longitude": 120.59,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "dew_point_2m",
            "apparent_temperature",
            "precipitation",
            "rain",
            "snow_depth",
            "snowfall",
            "weather_code",
            "pressure_msl",
            "surface_pressure",
            "cloud_cover",
            "cloud_cover_low",
            "cloud_cover_mid",
            "cloud_cover_high",
            "wind_speed_10m",
            "wind_direction_10m",
            "wind_gusts_10m",
            "surface_temperature",
            "soil_temperature_0_to_10cm",
            "visibility",
        ],
        "daily": [
            "daylight_duration",
            "precipitation_sum",
            "rain_sum",
            "wind_speed_10m_max",
            "wind_gusts_10m_max",
            "wind_direction_10m_dominant",
            "temperature_2m_max",
            "temperature_2m_min",
            "weather_code",
            "apparent_temperature_max",
            "apparent_temperature_min",
            "sunrise",
            "sunset",
        ],
        "timezone": "auto",
        "forecast_days": 16,
        "models": "cma_grapes_global",
    },

    "AirQualityHistoricalParams" : {
        "latitude": 31.3,
        "longitude": 120.59,
        "hourly": [
            "pm10",
            "pm2_5",
            "carbon_monoxide",
            "carbon_dioxide",
            "aerosol_optical_depth",
            "dust",
            "uv_index",
            "uv_index_clear_sky",
            "methane",
            "nitrogen_dioxide",
            "sulphur_dioxide",
            "ozone",
            "total_elementary_carbon",
            "residential_elementary_carbon",
        ],
        "current": [
            "uv_index_clear_sky",
            "uv_index",
            "dust",
            "ozone",
            "sulphur_dioxide",
            "nitrogen_dioxide",
            "carbon_monoxide",
            "pm2_5",
            "pm10",
        ],
        "timezone": "auto",
        "domains": "cams_global",
        "start_date": "2021-11-12",
        "end_date": "2026-11-12",
    },


    "WeatherHistoricalParams" : {
        "latitude": 31.3,
        "longitude": 120.59, 
        "start_date": "2021-11-07",
        "end_date": "2026-11-05",
        "daily": [
            "weather_code",
            "temperature_2m_max",
            "temperature_2m_min",
            "apparent_temperature_max",
            "apparent_temperature_min",
            "uv_index_clear_sky_max",
            "uv_index_max",
            "wind_speed_10m_max",
            "wind_gusts_10m_max",
            "sunrise",
            "sunset",
            "daylight_duration",
            "sunshine_duration",
            "moon_phase",
            "rain_sum",
            "precipitation_sum",
            "precipitation_probability_max",
        ],
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "dew_point_2m",
            "apparent_temperature",
            "precipitation_probability",
            "rain",
            "precipitation",
            "snowfall",
            "snow_depth",
            "weather_code",
            "pressure_msl",
            "surface_pressure",
            "wind_speed_10m",
            "cloud_cover",
            "cloud_cover_high",
            "cloud_cover_mid",
            "cloud_cover_low",
            "visibility",
            "wind_gusts_10m",
            "soil_temperature_0cm",
            "soil_temperature_6cm",
        ],
        "models": "best_match",
        "timezone": "auto",
    }
    

    
}


# {
# 	"0": "Clear sky",
# 	"1": "Mainly clear",
# 	"2": "Partly cloudy",
# 	"3": "Overcast",
# 	"45": "Fog",
# 	"48": "Depositing rime fog",
# 	"51": "Light drizzle",
# 	"53": "Moderate drizzle",
# 	"55": "Dense drizzle",
# 	"56": "Light freezing drizzle",
# 	"57": "Dense freezing drizzle",
# 	"61": "Slight rain",
# 	"63": "Moderate rain",
# 	"65": "Heavy rain",
# 	"66": "Light freezing rain",
# 	"67": "Heavy freezing rain",
# 	"71": "Slight snowfall",
# 	"73": "Moderate snowfall",
# 	"75": "Heavy snowfall",
# 	"77": "Snow grains",
# 	"80": "Slight rain showers",
# 	"81": "Moderate rain showers",
# 	"82": "Violent rain showers",
# 	"85": "Slight snow showers",
# 	"86": "Heavy snow showers",
# 	"95": "Thunderstorm",
# 	"96": "Thunderstorm with slight hail",
# 	"97": "Heavy thunderstorm",
# 	"99": "Thunderstorm with heavy hail"
# }




airQualityResponses = openmeteo.weather_api(urls[0], params["AirQualityParams"])
weatherResponses = openmeteo.weather_api(urls[1], params["WeatherForecastParams"])
airQualityHistoricalResponses = openmeteo.weather_api(urls[0], params["AirQualityHistoricalParams"])
weatherHistoricalResponses = openmeteo.weather_api(urls[2], params["WeatherHistoricalParams"])


weatherResponse = weatherResponses[0]
airQualityResponse = airQualityResponses[-1]
weatherHistoricalResponse = weatherHistoricalResponses[0]
airQualityHistoricalResponse = airQualityHistoricalResponses[0]


weatherHourly = weatherResponse.Hourly()
weatherDaily = weatherResponse.Daily()

weatherHistoricalDaily = weatherHistoricalResponse.Daily()
weatherHistoricalHourly = weatherHistoricalResponse.Hourly()

airQualityHourly = airQualityResponse.Hourly()
airQualityCurrent = airQualityResponse.Current()

airQualityHistoricalCurrent = airQualityHistoricalResponse.Current()
airQualityHistoricalHourly = airQualityHistoricalResponse.Hourly()


airQualityDict = {
    "Elevation" : airQualityResponse.Elevation(),
    "Latitude" : airQualityResponse.Latitude(),
    "Longtitude" : airQualityResponse.Longitude(),
    "Timezone Difference to GMT+0" : airQualityResponse.UtcOffsetSeconds(),

    "Current" : {
        "UV Index Clear Sky" : airQualityCurrent.Variables(0).Value(),  # ty: ignore[unresolved-attribute]
        "UV Index" : airQualityCurrent.Variables(1).Value(),  # ty: ignore[unresolved-attribute]
        "Dust" : airQualityCurrent.Variables(2).Value(),  # ty: ignore[unresolved-attribute]
        "Ozone" : airQualityCurrent.Variables(3).Value(),  # ty: ignore[unresolved-attribute]
        "Sulphur Dioxide" : airQualityCurrent.Variables(4).Value(),  # ty: ignore[unresolved-attribute]
        "Nitrogen Dioxide" : airQualityCurrent.Variables(5).Value(),  # ty: ignore[unresolved-attribute]
        "Carbon Monoxide" : airQualityCurrent.Variables(6).Value(),  # ty: ignore[unresolved-attribute]
        "pm2_5" : airQualityCurrent.Variables(7).Value(),  # ty: ignore[unresolved-attribute]
        "pm10" : airQualityCurrent.Variables(8).Value(),  # ty: ignore[unresolved-attribute]

    },

    "Hourly" : {
        "pm10" : airQualityHourly.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "pm2_5" : airQualityHourly.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Carbon Monoxide" : airQualityHourly.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Carbon Dioxide" : airQualityHourly.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Aerosol Optical Depth" : airQualityHourly.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Dust" : airQualityHourly.Variables(5).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index" : airQualityHourly.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index Clear Sky" : airQualityHourly.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Methane" : airQualityHourly.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Nitrogen Dioxide" : airQualityHourly.Variables(9).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sulphur Dioxide" : airQualityHourly.Variables(10).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Ozone" : airQualityHourly.Variables(11).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Total Elementary Carbon" : airQualityHourly.Variables(12).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Residential Elementary Carbon" : airQualityHourly.Variables(13).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
    },
}

weatherDict = {
    "Elevation" : weatherResponse.Elevation(),
    "Latitude" : weatherResponse.Latitude(),
    "Longtitude" : weatherResponse.Longitude(),
    "Timezone Difference to GMT+0" : weatherResponse.UtcOffsetSeconds(),

    "Daily" : {
        "Daylight Duration" : weatherDaily.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Precipitation Sum" : weatherDaily.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Rain Sum" : weatherDaily.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Speed 10m Max" : weatherDaily.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Gusts 10m Max" : weatherDaily.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Direction 10m Dominant" : weatherDaily.Variables(5).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Temperature 2m Max" : weatherDaily.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Temperature 2m Min" : weatherDaily.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Weather Code" : weatherDaily.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature Max" : weatherDaily.Variables(9).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature Min" : weatherDaily.Variables(10).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sunrise" : weatherDaily.Variables(11).ValuesInt64AsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sunset" : weatherDaily.Variables(12).ValuesInt64AsNumpy(),  # ty: ignore[unresolved-attribute]
    },

    "Hourly" : {
        "Temperature 2m" : weatherHourly.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Relative Humidity 2m" : weatherHourly.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Dew Point 2m" : weatherHourly.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature" : weatherHourly.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Precipitation" : weatherHourly.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Rain" : weatherHourly.Variables(5).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Snow Depth" : weatherHourly.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Snowfall" : weatherHourly.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Weather Code" : weatherHourly.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Pressure msl" : weatherHourly.Variables(9).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Surface Pressure" : weatherHourly.Variables(10).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover" : weatherHourly.Variables(11).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover Low" : weatherHourly.Variables(12).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover Mid" : weatherHourly.Variables(13).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover High" : weatherHourly.Variables(14).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Speed 10m" : weatherHourly.Variables(15).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Direction 10m" : weatherHourly.Variables(16).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Gusts 10m" : weatherHourly.Variables(17).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Surface Temperature" : weatherHourly.Variables(18).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Soil Temperature 0 to 10cm" : weatherHourly.Variables(19).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Visibility" : weatherHourly.Variables(20).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
    }
}

airQualityHistoricalDict = {
    "Elevation" : airQualityHistoricalResponse.Elevation(),
    "Latitude" : airQualityHistoricalResponse.Latitude(),
    "Longtitude" : airQualityHistoricalResponse.Longitude(),
    "Timezone Difference to GMT+0" : airQualityHistoricalResponse.UtcOffsetSeconds(),

    "Current" : {
        "UV Index Clear Sky" : airQualityHistoricalCurrent.Variables(0).Value(),  # ty: ignore[unresolved-attribute]
        "UV Index" : airQualityHistoricalCurrent.Variables(1).Value(),  # ty: ignore[unresolved-attribute]
        "Dust" : airQualityHistoricalCurrent.Variables(2).Value(),  # ty: ignore[unresolved-attribute]
        "Ozone" : airQualityHistoricalCurrent.Variables(3).Value(),  # ty: ignore[unresolved-attribute]
        "Sulphur Dioxide" : airQualityHistoricalCurrent.Variables(4).Value(),  # ty: ignore[unresolved-attribute]
        "Nitrogen Dioxide" : airQualityHistoricalCurrent.Variables(5).Value(),  # ty: ignore[unresolved-attribute]
        "Carbon Monoxide" : airQualityHistoricalCurrent.Variables(6).Value(),  # ty: ignore[unresolved-attribute]
        "pm2_5" : airQualityHistoricalCurrent.Variables(7).Value(),  # ty: ignore[unresolved-attribute]
        "pm10" : airQualityHistoricalCurrent.Variables(8).Value(),  # ty: ignore[unresolved-attribute]

    },

    "Hourly" : {
        "pm10" : airQualityHistoricalHourly.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "pm2_5" : airQualityHistoricalHourly.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Carbon Monoxide" : airQualityHistoricalHourly.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Carbon Dioxide" : airQualityHistoricalHourly.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Aerosol Optical Depth" : airQualityHistoricalHourly.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Dust" : airQualityHistoricalHourly.Variables(5).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index" : airQualityHistoricalHourly.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index Clear Sky" : airQualityHistoricalHourly.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Methane" : airQualityHistoricalHourly.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Nitrogen Dioxide" : airQualityHistoricalHourly.Variables(9).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sulphur Dioxide" : airQualityHistoricalHourly.Variables(10).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Ozone" : airQualityHistoricalHourly.Variables(11).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Total Elementary Carbon" : airQualityHistoricalHourly.Variables(12).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Residential Elementary Carbon" : airQualityHistoricalHourly.Variables(13).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
    },
}


weatherHistoricalDict = {
    "Elevation" : weatherHistoricalResponse.Elevation(),
    "Latitude" : weatherHistoricalResponse.Latitude(),
    "Longtitude" : weatherHistoricalResponse.Longitude(),
    "Timezone Difference to GMT+0" : weatherHistoricalResponse.UtcOffsetSeconds(),

    "Daily" : {
        "Weather Code" : weatherHistoricalDaily.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Temperature 2m Max" : weatherHistoricalDaily.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Temperature 2m Min" : weatherHistoricalDaily.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature Max" : weatherHistoricalDaily.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature Min" : weatherHistoricalDaily.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index Clear Sky Max" : weatherHistoricalDaily.Variables(5).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "UV Index Max" : weatherHistoricalDaily.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Speed 10m Max" : weatherHistoricalDaily.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Gust 10m Max" : weatherHistoricalDaily.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sunrise" : weatherHistoricalDaily.Variables(9).ValuesInt64AsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sunset" : weatherHistoricalDaily.Variables(10).ValuesInt64AsNumpy(),  # ty: ignore[unresolved-attribute]
        "Daylight Duration" : weatherHistoricalDaily.Variables(11).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Sunshine Duration" : weatherHistoricalDaily.Variables(12).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Moon Phase" : weatherHistoricalDaily.Variables(13).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Rain Sum" : weatherHistoricalDaily.Variables(14).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Precipitation Sum" : weatherHistoricalDaily.Variables(15).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Precipitation Probability Max" : weatherHistoricalDaily.Variables(16).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
    },

    "Hourly" : {
        "Temperature 2m" : weatherHistoricalHourly.Variables(0).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Relative Humidity 2m" : weatherHistoricalHourly.Variables(1).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Dew Point 2m" : weatherHistoricalHourly.Variables(2).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Apparent Temperature" : weatherHistoricalHourly.Variables(3).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Precipitation Probability" : weatherHistoricalHourly.Variables(4).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Rain" : weatherHistoricalHourly.Variables(5).ValuesAsNumpy(),  # ty: ignore[missing-union-attribute]
        "Precipitation" : weatherHistoricalHourly.Variables(6).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Snowfall" : weatherHistoricalHourly.Variables(7).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Snow Depth" : weatherHistoricalHourly.Variables(8).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Weather Code" : weatherHistoricalHourly.Variables(9).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Pressure Msl" : weatherHistoricalHourly.Variables(10).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Surface Pressure" : weatherHistoricalHourly.Variables(11).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Speed 10m" : weatherHistoricalHourly.Variables(12).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover" : weatherHistoricalHourly.Variables(13).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover High" : weatherHistoricalHourly.Variables(14).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover Mid" : weatherHistoricalHourly.Variables(15).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Cloud Cover Low" : weatherHistoricalHourly.Variables(16).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Visibility" : weatherHistoricalHourly.Variables(17).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Wind Gusts 10m" : weatherHistoricalHourly.Variables(18).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Soil Temperature 0cm" : weatherHistoricalHourly.Variables(19).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
        "Soil Temperature 6cm" : weatherHistoricalHourly.Variables(20).ValuesAsNumpy(),  # ty: ignore[unresolved-attribute]
    } 
}

# with open("../logs/weatherTest/AirQualityTest.txt", "a+") as file:
#     file.write(createWriteableStruct(airQualityDict))
#
# with open("../logs/weatherTest/ForecastTest.txt", "a+") as file:
#     file.write(createWriteableStruct(weatherDict))


airQualityHourlyData = {
    "date" : pd.date_range(
        start = pd.to_datetime(airQualityHourly.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        end = pd.to_datetime(airQualityHourly.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        freq = pd.Timedelta(seconds = airQualityHourly.Interval()),  # ty: ignore[unresolved-attribute]
        inclusive = "left"
    ).tz_convert(airQualityResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}


airQualityHourlyData["pm10"] = airQualityDict["Hourly"]["pm10"]
airQualityHourlyData["pm2_5"] = airQualityDict["Hourly"]["pm2_5"]
airQualityHourlyData["Carbon Dioxide"] = airQualityDict["Hourly"]["Carbon Dioxide"]
airQualityHourlyData["Carbon Monoxide"] = airQualityDict["Hourly"]["Carbon Monoxide"]
airQualityHourlyData["Aerosol Optical Depth"] = airQualityDict["Hourly"]["Aerosol Optical Depth"]
airQualityHourlyData["Dust"] = airQualityDict["Hourly"]["Dust"]
airQualityHourlyData["UV Index"] = airQualityDict["Hourly"]["UV Index"]
airQualityHourlyData["UV Index Clear Sky"] = airQualityDict["Hourly"]["UV Index Clear Sky"]
airQualityHourlyData["Methane"] = airQualityDict["Hourly"]["Methane"]
airQualityHourlyData["Nitrogen Dioxide"] = airQualityDict["Hourly"]["Nitrogen Dioxide"]
airQualityHourlyData["Sulphur Dioxide"] = airQualityDict["Hourly"]["Sulphur Dioxide"]
airQualityHourlyData["Ozone"] = airQualityDict["Hourly"]["Ozone"]
airQualityHourlyData["Total Elementary Carbon"] = airQualityDict["Hourly"]["Total Elementary Carbon"]
airQualityHourlyData["Residential Elementary Carbon"] = airQualityDict["Hourly"]["Residential Elementary Carbon"]


airQualityHistoricalHourlyData = {
    "date" : pd.date_range(
        start = pd.to_datetime(airQualityHistoricalHourly.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        end = pd.to_datetime(airQualityHistoricalHourly.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        freq = pd.Timedelta(seconds = airQualityHistoricalHourly.Interval()),  # ty: ignore[unresolved-attribute]
        inclusive = "left"
    ).tz_convert(airQualityResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}

airQualityHistoricalHourlyData["pm10"] = airQualityHistoricalDict["Hourly"]["pm10"]
airQualityHistoricalHourlyData["pm2_5"] = airQualityHistoricalDict["Hourly"]["pm2_5"]
airQualityHistoricalHourlyData["Carbon Dioxide"] = airQualityHistoricalDict["Hourly"]["Carbon Dioxide"]
airQualityHistoricalHourlyData["Carbon Monoxide"] = airQualityHistoricalDict["Hourly"]["Carbon Monoxide"]
airQualityHistoricalHourlyData["Aerosol Optical Depth"] = airQualityHistoricalDict["Hourly"]["Aerosol Optical Depth"]
airQualityHistoricalHourlyData["Dust"] = airQualityHistoricalDict["Hourly"]["Dust"]
airQualityHistoricalHourlyData["UV Index"] = airQualityHistoricalDict["Hourly"]["UV Index"]
airQualityHistoricalHourlyData["UV Index Clear Sky"] = airQualityHistoricalDict["Hourly"]["UV Index Clear Sky"]
airQualityHistoricalHourlyData["Methane"] = airQualityHistoricalDict["Hourly"]["Methane"]
airQualityHistoricalHourlyData["Nitrogen Dioxide"] = airQualityHistoricalDict["Hourly"]["Nitrogen Dioxide"]
airQualityHistoricalHourlyData["Sulphur Dioxide"] = airQualityHistoricalDict["Hourly"]["Sulphur Dioxide"]
airQualityHistoricalHourlyData["Ozone"] = airQualityHistoricalDict["Hourly"]["Ozone"]
airQualityHistoricalHourlyData["Total Elementary Carbon"] = airQualityHistoricalDict["Hourly"]["Total Elementary Carbon"]
airQualityHistoricalHourlyData["Residential Elementary Carbon"] = airQualityHistoricalDict["Hourly"]["Residential Elementary Carbon"]

weatherHourlyData = {
    "date" : pd.date_range(
        start = pd.to_datetime(weatherHourly.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        end = pd.to_datetime(weatherHourly.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        freq = pd.Timedelta(seconds = weatherHourly.Interval()),  # ty: ignore[unresolved-attribute]
        inclusive = "left"
    ).tz_convert(weatherResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}

weatherDailyData = {
    "date": pd.date_range(
        start = pd.to_datetime(weatherDaily.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        end =  pd.to_datetime(weatherDaily.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        freq = pd.Timedelta(seconds = weatherDaily.Interval()),  # ty: ignore[unresolved-attribute]
        inclusive = "left"
    ).tz_convert(weatherResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}

weatherHourlyData["Temperature 2m"] = weatherDict["Hourly"]["Temperature 2m"] 
weatherHourlyData["Relative Humidity 2m"] = weatherDict["Hourly"]["Relative Humidity 2m"]
weatherHourlyData["Dew Point 2m"] = weatherDict["Hourly"]["Dew Point 2m"]
weatherHourlyData["Apparent Temperature"] = weatherDict["Hourly"]["Apparent Temperature"]
weatherHourlyData["Precipitation"] = weatherDict["Hourly"]["Precipitation"]
weatherHourlyData["Rain"] = weatherDict["Hourly"]["Rain"]
weatherHourlyData["Snow Depth"] = weatherDict["Hourly"]["Snow Depth"]
weatherHourlyData["Snowfall"] = weatherDict["Hourly"]["Snowfall"]
weatherHourlyData["Weather Code"] = weatherDict["Hourly"]["Weather Code"]
weatherHourlyData["Pressure msl"] = weatherDict["Hourly"]["Pressure msl"]
weatherHourlyData["Surface Pressure"] = weatherDict["Hourly"]["Surface Pressure"]
weatherHourlyData["Cloud Cover"] = weatherDict["Hourly"]["Cloud Cover"]
weatherHourlyData["Cloud Cover Low"] = weatherDict["Hourly"]["Cloud Cover Low"]
weatherHourlyData["Cloud Cloud Cover Mid"] = weatherDict["Hourly"]["Cloud Cover Mid"]
weatherHourlyData["Cloud Cover High"] = weatherDict["Hourly"]["Cloud Cover High"]
weatherHourlyData["Wind Speed 10m"] = weatherDict["Hourly"]["Wind Speed 10m"]
weatherHourlyData["Wind Direction 10m"] = weatherDict["Hourly"]["Wind Direction 10m"]
weatherHourlyData["Wind Gusts 10m"] = weatherDict["Hourly"]["Wind Gusts 10m"]
weatherHourlyData["Surface Temperature"] = weatherDict["Hourly"]["Surface Temperature"]
weatherHourlyData["Soil Temperature 0 to 10cm"] = weatherDict["Hourly"]["Soil Temperature 0 to 10cm"]
weatherHourlyData["Visibility"] = weatherDict["Hourly"]["Visibility"]

weatherDailyData["Daylight Duration"] = weatherDict["Daily"]["Daylight Duration"] 
weatherDailyData["Precipitation Sum"] = weatherDict["Daily"]["Precipitation Sum"]
weatherDailyData["Rain Sum"] = weatherDict["Daily"]["Rain Sum"]
weatherDailyData["Wind Speed 10m Max"] = weatherDict["Daily"]["Wind Speed 10m Max"]
weatherDailyData["Wind Wind Gusts 10m Max"] = weatherDict["Daily"]["Wind Gusts 10m Max"]
weatherDailyData["Wind Wind Direction 10m Dominant"] = weatherDict["Daily"]["Wind Direction 10m Dominant"]
weatherDailyData["Temperature 2m Max"] = weatherDict["Daily"]["Temperature 2m Max"]
weatherDailyData["Temperature 2m Min"] = weatherDict["Daily"]["Temperature 2m Min"]
weatherDailyData["Weather Code"] = weatherDict["Daily"]["Weather Code"]
weatherDailyData["Apparent Temperature Max"] = weatherDict["Daily"]["Apparent Temperature Max"]
weatherDailyData["Apparent Temperature Min"] = weatherDict["Daily"]["Apparent Temperature Min"]
weatherDailyData["Sunrise"] = pd.to_datetime(weatherDict["Daily"]["Sunrise"], unit = "s", utc = True).tz_convert(weatherResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
weatherDailyData["Sunset"] = pd.to_datetime(weatherDict["Daily"]["Sunset"], unit = "s", utc = True).tz_convert(weatherResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]

weatherHistoricalHourlyData = {
    "date" : pd.date_range(
        start = pd.to_datetime(weatherHistoricalHourly.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        end = pd.to_datetime(weatherHistoricalHourly.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
        freq = pd.Timedelta(seconds = weatherHistoricalHourly.Interval()),  # ty: ignore[unresolved-attribute]
        inclusive = "left"
    ).tz_convert(weatherHistoricalResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}

weatherHistoricalDailyData = {
	"date": pd.date_range(
		start = pd.to_datetime(weatherHistoricalDaily.Time(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
		end =  pd.to_datetime(weatherHistoricalDaily.TimeEnd(), unit = "s", utc = True),  # ty: ignore[unresolved-attribute]
		freq = pd.Timedelta(seconds = weatherHistoricalDaily.Interval()),  # ty: ignore[unresolved-attribute]
		inclusive = "left"
	).tz_convert(weatherHistoricalResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
}

weatherHistoricalHourlyData["Temperature 2m"] = weatherHistoricalDict["Hourly"]["Temperature 2m"]
weatherHistoricalHourlyData["Relative Humidity 2m"] = weatherHistoricalDict["Hourly"]["Relative Humidity 2m"]
weatherHistoricalHourlyData["Dew Point 2m"] = weatherHistoricalDict["Hourly"]["Dew Point 2m"]
weatherHistoricalHourlyData["Apparent Temperature"] = weatherHistoricalDict["Hourly"]["Apparent Temperature"]
weatherHistoricalHourlyData["Precipitation Probability"] = weatherHistoricalDict["Hourly"]["Precipitation Probability"]
weatherHistoricalHourlyData["Rain"] = weatherHistoricalDict["Hourly"]["Rain"]
weatherHistoricalHourlyData["Precipitation"] = weatherHistoricalDict["Hourly"]["Precipitation"]
weatherHistoricalHourlyData["Snowfall"] = weatherHistoricalDict["Hourly"]["Snowfall"]
weatherHistoricalHourlyData["Snow Depth"] = weatherHistoricalDict["Hourly"]["Snow Depth"]
weatherHistoricalHourlyData["Weather Code"] = weatherHistoricalDict["Hourly"]["Weather Code"]
weatherHistoricalHourlyData["Pressure Msl"] = weatherHistoricalDict["Hourly"]["Pressure Msl"]
weatherHistoricalHourlyData["Surface Pressure"] = weatherHistoricalDict["Hourly"]["Surface Pressure"]
weatherHistoricalHourlyData["Wind Speed 10m"] = weatherHistoricalDict["Hourly"]["Wind Speed 10m"]
weatherHistoricalHourlyData["Cloud Cover"] = weatherHistoricalDict["Hourly"]["Cloud Cover"]
weatherHistoricalHourlyData["Cloud Cover High"] = weatherHistoricalDict["Hourly"]["Cloud Cover High"]
weatherHistoricalHourlyData["Cloud Cover Mid"] = weatherHistoricalDict["Hourly"]["Cloud Cover Mid"]
weatherHistoricalHourlyData["Cloud Cover High"] = weatherHistoricalDict["Hourly"]["Cloud Cover High"]
weatherHistoricalHourlyData["Visibility"] = weatherHistoricalDict["Hourly"]["Visibility"]
weatherHistoricalHourlyData["Wind Gusts 10m"] = weatherHistoricalDict["Hourly"]["Wind Gusts 10m"]
weatherHistoricalHourlyData["Soil Temperature 0cm"] = weatherHistoricalDict["Hourly"]["Soil Temperature 0cm"]
weatherHistoricalHourlyData["Soil Temperature 6cm"] = weatherHistoricalDict["Hourly"]["Soil Temperature 6cm"]

weatherHistoricalDailyData["Weather Code"] = weatherHistoricalDict["Daily"]["Weather Code"]
weatherHistoricalDailyData["Temperature 2m Max"] = weatherHistoricalDict["Daily"]["Temperature 2m Max"]
weatherHistoricalDailyData["Temperature 2m Min"] = weatherHistoricalDict["Daily"]["Temperature 2m Min"]
weatherHistoricalDailyData["Apparent Temperature Max"] = weatherHistoricalDict["Daily"]["Apparent Temperature Max"]
weatherHistoricalDailyData["Apparent Temperature Min"] = weatherHistoricalDict["Daily"]["Apparent Temperature Min"]
weatherHistoricalDailyData["UV Index Clear Sky Max"] = weatherHistoricalDict["Daily"]["UV Index Clear Sky Max"]
weatherHistoricalDailyData["UV Index Max"] = weatherHistoricalDict["Daily"]["UV Index Max"]
weatherHistoricalDailyData["Wind Speed 10m Max"] = weatherHistoricalDict["Daily"]["Wind Speed 10m Max"]
weatherHistoricalDailyData["Wind Gust 10m Max"] = weatherHistoricalDict["Daily"]["Wind Gust 10m Max"]
weatherHistoricalDailyData["Sunrise"] = pd.to_datetime(weatherHistoricalDict["Daily"]["Sunrise"], unit = "s", utc = True).tz_convert(weatherHistoricalResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
weatherHistoricalDailyData["Sunset"] = pd.to_datetime(weatherHistoricalDict["Daily"]["Sunset"], unit = "s", utc = True).tz_convert(weatherHistoricalResponse.Timezone().decode())  # ty: ignore[unresolved-attribute]
weatherHistoricalDailyData["Daylight Duration"] = weatherHistoricalDict["Daily"]["Daylight Duration"]
weatherHistoricalDailyData["Sunshine Duration"] = weatherHistoricalDict["Daily"]["Sunshine Duration"]
weatherHistoricalDailyData["Moon Phase"] = weatherHistoricalDict["Daily"]["Moon Phase"]
weatherHistoricalDailyData["Rain Sum"] = weatherHistoricalDict["Daily"]["Rain Sum"]
weatherHistoricalDailyData["Precipitation Sum"] = weatherHistoricalDict["Daily"]["Precipitation Sum"]
weatherHistoricalDailyData["Precipitation Probability Max"] = weatherHistoricalDict["Daily"]["Precipitation Probability Max"]

airQualityHourlyDataFrame = pd.DataFrame(data=airQualityHourlyData)

airQualityHistoricalHourlyDataFrame = pd.DataFrame(data=airQualityHistoricalHourlyData)

weatherHourlyDataFrame = pd.DataFrame(data=weatherHourlyData)
weatherDailyDataFrame = pd.DataFrame(data=weatherDailyData)

weatherHistoricalHourlyDataFrame = pd.DataFrame(data=weatherHistoricalHourlyData)
weatherHistoricalDailyDataFrame = pd.DataFrame(data=weatherHistoricalDailyData)

airQualityHourlyDataFrame.to_csv("../logs/AirQualityHourly.csv")

airQualityHistoricalHourlyDataFrame.to_csv("../logs/AirQualityHistoricalHourly.csv")

weatherHourlyDataFrame.to_csv("../logs/WeatherForecastHourly.csv")
weatherDailyDataFrame.to_csv("../logs/WeatherForecastDaily.csv")

weatherHistoricalHourlyDataFrame.to_csv("../logs/WeatherHistoricalHourly.csv")
weatherHistoricalDailyDataFrame.to_csv("../logs/WeatherHistoricalDaily.csv")
