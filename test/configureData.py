import sys

import numpy as np
import pandas as pd

pathToFinalLog = "/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/finalCleanedUpData/"

pastAQHourlydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/AirQualityHistoricalHourly.csv")
futureAQHourlydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/AirQualityHourly.csv")

pastWHourlydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/WeatherHistoricalHourly.csv")
futureWHourlydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/WeatherForecastHourly.csv")

pastWDailydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/WeatherHistoricalDaily.csv")
futureWDailydf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/rawDataFromAPI/WeatherForecastDaily.csv")


pastAQHourlydf["date"] = pd.to_datetime(pastAQHourlydf["date"])
pastAQHourlydf["date"] = pastAQHourlydf["date"].dt.tz_localize(None)

futureAQHourlydf["date"] = pd.to_datetime(futureAQHourlydf["date"])
futureAQHourlydf["date"] = futureAQHourlydf["date"].dt.tz_localize(None)

pastWHourlydf["date"] = pd.to_datetime(pastWHourlydf["date"])
pastWHourlydf["date"] = pastWHourlydf["date"].dt.tz_localize(None)

futureWHourlydf["date"] = pd.to_datetime(futureWHourlydf["date"])
futureWHourlydf["date"] = futureWHourlydf["date"].dt.tz_localize(None)

pastWDailydf["date"] = pd.to_datetime(pastWDailydf["date"])
pastWDailydf["date"] = pastWDailydf["date"].dt.tz_localize(None)

futureWDailydf["date"] = pd.to_datetime(futureWDailydf["date"])
futureWDailydf["date"] = futureWDailydf["date"].dt.tz_localize(None)

pastAQHourlydf.set_index("date", inplace=True)
futureAQHourlydf.set_index("date", inplace=True)

pastWHourlydf.set_index("date", inplace=True)
futureWHourlydf.set_index("date", inplace=True)

pastWDailydf.set_index("date", inplace=True)
futureWDailydf.set_index("date", inplace=True)


print(pastAQHourlydf)
print()
print(futureAQHourlydf)
print()
print(pastWHourlydf)
print()
print(futureWHourlydf)
print()
print(pastWDailydf)
print()
print(futureWDailydf)

print(pastAQHourlydf.index)
print()
print(futureAQHourlydf.index)
print()
print(pastWHourlydf.index)
print()
print(futureWHourlydf.index)
print()
print(pastWDailydf.index)
print()
print(futureWDailydf.index)

print(pastAQHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureAQHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWDailydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWDailydf.index.month.unique())  # ty: ignore[unresolved-attribute]

print(pastAQHourlydf.index.hour.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureAQHourlydf.index.hour.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWHourlydf.index.hour.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWHourlydf.index.hour.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWDailydf.index.hour.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWDailydf.index.hour.unique())  # ty: ignore[unresolved-attribute]


monthToSeason = {
    12 : "Winter", 1 : "Winter", 2 : "Winter",
    3 : "Spring", 4 : "Spring", 5 : "Spring",
    6 : "Summer", 7 : "Summer", 8 : "Summer",
    9 : "Fall", 10 : "Fall", 11 : "Fall"
}

pastAQHourlydf["Season"] = pastAQHourlydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
pastAQHourlydf["Year"] = pastAQHourlydf.index.year  # ty: ignore[unresolved-attribute]

futureAQHourlydf["Season"] = futureAQHourlydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
futureAQHourlydf["Year"] = futureAQHourlydf.index.year  # ty: ignore[unresolved-attribute]

pastWHourlydf["Season"] = pastWHourlydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
pastWHourlydf["Year"] = pastWHourlydf.index.year  # ty: ignore[unresolved-attribute]

futureWHourlydf["Season"] = futureWHourlydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
futureWHourlydf["Year"] = futureWHourlydf.index.year  # ty: ignore[unresolved-attribute]

pastWDailydf["Season"] = pastWDailydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
pastWDailydf["Year"] = pastWDailydf.index.year  # ty: ignore[unresolved-attribute]

futureWDailydf["Season"] = futureWDailydf.index.month.map(monthToSeason)  # ty: ignore[unresolved-attribute]
futureWDailydf["Year"] = futureWDailydf.index.year  # ty: ignore[unresolved-attribute]


print("-----------------------------------")
print("     After Seasons...")
print("-----------------------------------")
print()


print(pastAQHourlydf)
print()
print(futureAQHourlydf)
print()
print(pastWHourlydf)
print()
print(futureWHourlydf)
print()
print(pastWDailydf)
print()
print(futureWDailydf)

print(pastAQHourlydf.index)
print()
print(futureAQHourlydf.index)
print()
print(pastWHourlydf.index)
print()
print(futureWHourlydf.index)
print()
print(pastWDailydf.index)
print()
print(futureWDailydf.index)

print(pastAQHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureAQHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWHourlydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(pastWDailydf.index.month.unique())  # ty: ignore[unresolved-attribute]
print()
print(futureWDailydf.index.month.unique())  # ty: ignore[unresolved-attribute]

print(pastAQHourlydf["Season"].unique())
print()
print(futureAQHourlydf["Season"].unique())
print()
print(pastWHourlydf["Season"].unique())
print()
print(futureWHourlydf["Season"].unique())
print()
print(pastWDailydf["Season"].unique())
print()
print(futureWDailydf["Season"].unique())

print(pastAQHourlydf["Year"].unique())
print()
print(futureAQHourlydf["Year"].unique())
print()
print(pastWHourlydf["Year"].unique())
print()
print(futureWHourlydf["Year"].unique())
print()
print(pastWDailydf["Year"].unique())
print()
print(futureWDailydf["Year"].unique())




pastAQHourlyRawLoss = pastAQHourlydf["UV Index Clear Sky"] - pastAQHourlydf["UV Index"]
pastAQHourlydf["UV Loss"] = np.where(pastAQHourlydf["UV Index Clear Sky"] > 0, pastAQHourlyRawLoss, np.nan)

futureAQHourlyRawLoss = futureAQHourlydf["UV Index Clear Sky"] - futureAQHourlydf["UV Index"]
futureAQHourlydf["UV Loss"] = np.where(futureAQHourlydf["UV Index Clear Sky"] > 0, futureAQHourlyRawLoss, np.nan)

print("-----------------------------------")
print("     After Custom...")
print("-----------------------------------")
print()

print(pastAQHourlydf)
print()
print(futureAQHourlydf)
print()

print(pastAQHourlydf["UV Loss"].unique())
print()
print(futureAQHourlydf["UV Loss"].unique())
print()



# Load all of the configured data into CSV before plotting

try:
    pastAQHourlydf.to_csv(pathToFinalLog + "Historical_AirQuality_Hourly.csv")
    futureAQHourlydf.to_csv(pathToFinalLog + "Forecast_AirQuality_Hourly.csv")

    pastWHourlydf.to_csv(pathToFinalLog + "Historical_Weather_Hourly.csv")
    futureWHourlydf.to_csv(pathToFinalLog + "Forecast_Weather_Hourly.csv")

    pastWDailydf.to_csv(pathToFinalLog + "Historical_Weather_Daily.csv")
    futureWDailydf.to_csv(pathToFinalLog + "Forecast_Weather_Daily.csv")

except Exception as e:  # noqa: BLE001
    print(e)
    sys.exit()
    
finally:
    print("DONE")
