import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.lines import Line2D

HourlyHistWdf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/finalCleanedUpData/Historical_Weather_Hourly.csv")
HourlyHistWdf["date"] = pd.to_datetime(HourlyHistWdf["date"])
HourlyHistWdf["date"] = HourlyHistWdf["date"].dt.tz_localize(None)
HourlyHistWdf.set_index("date", inplace=True)

DailyHistWdf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/finalCleanedUpData/Historical_Weather_Daily.csv")
DailyHistWdf["date"] = pd.to_datetime(DailyHistWdf["date"])
DailyHistWdf["date"] = DailyHistWdf["date"].dt.tz_localize(None)
DailyHistWdf.set_index("date", inplace=True)

HourlyHistAQdf = pd.read_csv("/home/buckawk32/Nethika/CODE/PersonalProjects/dataCollection/logs/openmeteo/finalCleanedUpData/Historical_AirQuality_Hourly.csv")
HourlyHistAQdf["date"] = pd.to_datetime(HourlyHistAQdf["date"])
HourlyHistAQdf["date"] = HourlyHistAQdf["date"].dt.tz_localize(None)
HourlyHistAQdf.set_index("date", inplace=True)


# Done
solarColsDict = {
    "Air Quality" : {
        "UV Loss" : "mean",
        "Aerosol Optical Depth" : "mean",
    },
}

# Done
thermalColsDict = {
    "Daily" : {
        "Temperature 2m Max"   : "mean",
        "Temperature 2m Min"   : "mean",
    },
    "Hourly" : {
        "Apparent Temperature" : "mean",
        "Dew Point 2m"         : "mean",
        "Soil Temperature 6cm" : "mean",
    }
}

# Done
rainColsDict = {
    "Hourly" : {
        "Precipitation"        : "sum",
        "Relative Humidity 2m" : "mean",
    }
}

# Done
gasColsDict = {
    "Hourly" : {
        "Carbon Monoxide"  : "mean",
        "Nitrogen Dioxide" : "mean",
        "Sulphur Dioxide"  : "mean",
    }
}

carbonColsDict = {
    "Hourly" : {
        "Carbon Dioxide"   : "mean",
    }
}


# Done
pmColsDict = {
    "Hourly" : {
        "pm10"  : "mean",
        "pm2_5" : "mean",
        "Dust"  : "mean",
        "Ozone" : "mean",
    }
}


# Done
hazeDriverColsDict = {
    "Air Quality" : {
        "pm2_5"            : "mean",
    },
    "Weather" : {
        "Surface Pressure" : "mean",
        "Wind Speed 10m"   : "mean",
    }
}




CUSTOM_GRAPH_HANDLES = {
    "pmDF" : [
        Line2D([0], [0], label="Ozone", linewidth=2, linestyle="solid", color="crimson"), 
        Line2D([0], [0], label="pm10", linewidth=2, linestyle="dashed", color="darkturquoise"), 
        Line2D([0], [0], label="pm2_5", linewidth=2, linestyle="solid", color="steelblue"), 
        Line2D([0], [0], label="Dust", linewidth=2, linestyle="dashdot", color="limegreen")
    ],

    "gasesDF" : [
        Line2D([0], [0], label="Carbon Monoxide", linewidth=2, linestyle="solid", color="crimson"),
        Line2D([0], [0], label="Nitrogen Dioxide", linewidth=2, linestyle="solid", color="darkturquoise"), 
        Line2D([0], [0], label="Sulphur Dioxide", linewidth=2, linestyle="solid", color="limegreen"), 
    ],

    "hazeDriverDF" : [
        Line2D([0], [0], label="pm2_5", linewidth=2, linestyle="solid", color="crimson"),
        Line2D([0], [0], label="Wind Speed 10m", linewidth=2, linestyle="dashed", color="salmon"), 
        Line2D([0], [0], label="Surface Pressure", linewidth=2, linestyle="solid", color="steelblue"), 
    ],

    "rainDF" : [
        Line2D([0], [0], label="Precipitation", linewidth=2, linestyle="solid", color="crimson"),
        Line2D([0], [0], label="Relative Humidity 2m", linewidth=2, linestyle="solid", color="steelblue"), 
    ],
}






#  NOTE: HazeDriverDF Done 
hazeDriverAQDF = HourlyHistAQdf[hazeDriverColsDict["Air Quality"].keys()].resample("ME").agg(hazeDriverColsDict["Air Quality"])
hazeDriverWDF = HourlyHistWdf[hazeDriverColsDict["Weather"].keys()].resample("ME").agg(hazeDriverColsDict["Weather"])

hazeDriverDF = hazeDriverAQDF.join(hazeDriverWDF, how="outer")

print(hazeDriverDF)

sns.set_theme(style="whitegrid")

fig, ax1 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    data=hazeDriverDF,
    x=hazeDriverDF.index,
    y="pm2_5",
    linewidth=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][0].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][0].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][0].get_linestyle(),
    ax=ax1,
)
sns.lineplot(
    data=hazeDriverDF,
    x=hazeDriverDF.index,
    y="Wind Speed 10m",
    linewidth=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][1].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][1].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][1].get_linestyle(),
    ax=ax1,
)
ax1.set_ylabel("pm2_5 (PPM) / Wind Speed 10m ", fontsize=11)
ax1.tick_params(axis="y")

ax2 = ax1.twinx()
sns.lineplot(
    data=hazeDriverDF,
    x=hazeDriverDF.index,
    y="Surface Pressure",
    linewidth=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][2].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][2].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["hazeDriverDF"][2].get_linestyle(),
    ax=ax2,
)
ax2.set_ylabel("Surface Pressure", fontsize=11)
ax2.tick_params(axis="y")
ax2.grid(False)

ax1.legend(handles=CUSTOM_GRAPH_HANDLES["hazeDriverDF"], title="Parameters", bbox_to_anchor=(1.02, 1,), loc = "upper left")

plt.title(
    "Suzhou Haze and Visibility Trends (2021 ~ 2026)",
    fontsize = 14,
    fontweight = "bold",
    pad = 15
)

fig.tight_layout()

plt.show() 



#  NOTE: GasesDF Done
gasesDF = HourlyHistAQdf[gasColsDict["Hourly"].keys()].resample("ME").agg(gasColsDict["Hourly"])

print(gasesDF)

fig, ax1 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    data=gasesDF,
    x=gasesDF.index,
    y="Carbon Monoxide",
    linewidth=CUSTOM_GRAPH_HANDLES["gasesDF"][0].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["gasesDF"][0].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["gasesDF"][0].get_linestyle(),
    ax=ax1,
)
ax1.set_ylabel("CO (ug/m^3)", fontsize=11)
ax1.tick_params(axis="y")

ax2 = ax1.twinx()
sns.lineplot(
    data=gasesDF,
    x=gasesDF.index,
    y="Nitrogen Dioxide",
    linewidth=CUSTOM_GRAPH_HANDLES["gasesDF"][1].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["gasesDF"][1].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["gasesDF"][1].get_linestyle(),
    ax=ax2,
)
sns.lineplot(
    data=gasesDF,
    x=gasesDF.index,
    y="Sulphur Dioxide",
    linewidth=CUSTOM_GRAPH_HANDLES["gasesDF"][2].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["gasesDF"][2].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["gasesDF"][2].get_linestyle(),
    ax=ax2,
)
ax2.set_ylabel("NO2 and SO2 (ug/m^3)", fontsize=11)
ax2.tick_params(axis="y")
ax2.grid(False)


ax1.legend(handles=CUSTOM_GRAPH_HANDLES["gasesDF"], title="Parameters", bbox_to_anchor=(1.02, 1,), loc = "upper left")


plt.title(
    "Suzhou Combustion Gases Trends (2021 ~ 2026)",
    fontweight="bold",
    fontsize=14,
    pad=15
)

fig.tight_layout()

plt.show()



#  NOTE: carbonDF DONE
carbonDF = HourlyHistAQdf[carbonColsDict["Hourly"].keys()].resample("ME").agg(carbonColsDict["Hourly"])

print(carbonDF)

sns.lineplot(data=carbonDF, dashes=False, linewidth=2)

plt.title(
    "Suzhou Carbon Dioxide Trends (2024 ~ 2026)",
    fontsize = 14,
    fontweight = "bold",
    pad = 15
)

plt.xlabel("Time in Years", fontsize = 11)
plt.ylabel("PPM", fontsize = 11)
plt.legend(title="Parameters", bbox_to_anchor=(1.02, 1), loc = "upper left")

plt.tight_layout()

plt.show()



#  NOTE: TempDF Done
tempHourlyDF = HourlyHistWdf[thermalColsDict["Hourly"].keys()].resample("ME").agg(thermalColsDict["Hourly"])
tempDailyDF = DailyHistWdf[thermalColsDict["Daily"].keys()].resample("ME").agg(thermalColsDict["Daily"])

tempDF = tempHourlyDF.join(tempDailyDF, how="outer")

print(tempDF)

sns.lineplot(data=tempDF, dashes=False, linewidth=2)

plt.title(
    "Suzhou Temperature Trends (2021 ~ 2026)",
    fontsize = 14,
    fontweight = "bold",
    pad = 15
)

plt.xlabel("Time in Years", fontsize = 11)
plt.ylabel("Degrees (C)", fontsize = 11)
plt.legend(title="Parameters", bbox_to_anchor=(1.02, 1), loc = "upper left")

plt.tight_layout()

plt.show()



#  NOTE: RainDF DONE
rainDF = HourlyHistWdf[rainColsDict["Hourly"].keys()].resample("ME").agg(rainColsDict["Hourly"])

print(rainDF)


fig, ax1 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    data=rainDF,
    x=rainDF.index,
    y="Precipitation",
    linewidth=CUSTOM_GRAPH_HANDLES["rainDF"][0].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["rainDF"][0].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["rainDF"][0].get_linestyle(),
    ax=ax1,
)
ax1.set_ylabel("Precipitaiton (mm)", fontsize=11)
ax1.tick_params(axis="y")

ax2 = ax1.twinx()
sns.lineplot(
    data=rainDF,
    x=rainDF.index,
    y="Relative Humidity 2m",
    linewidth=CUSTOM_GRAPH_HANDLES["rainDF"][1].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["rainDF"][1].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["rainDF"][1].get_linestyle(),
    ax=ax2,
)
ax2.set_ylabel("Relative Humidity 2m (0 ~ 100 %)", fontsize=11)
ax2.tick_params(axis="y")
ax2.grid(False)

ax1.legend(handles=CUSTOM_GRAPH_HANDLES["rainDF"], title="Parameters", bbox_to_anchor=(1.02, 1,), loc = "upper left")


plt.title(
    "Suzhou RainFall Trends (2021 ~ 2026)",
    fontweight="bold",
    fontsize=14,
    pad=15
)

fig.tight_layout()

plt.show()



#  NOTE: pmDF needs definite legend
pmDF = HourlyHistAQdf[pmColsDict["Hourly"].keys()].resample("ME").agg(pmColsDict["Hourly"])

print(pmDF)

fig, ax1 = plt.subplots(figsize=(12, 5))

sns.lineplot(
    data=pmDF,
    x=pmDF.index,
    y="Ozone",
    linewidth=CUSTOM_GRAPH_HANDLES["pmDF"][0].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["pmDF"][0].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["pmDF"][0].get_linestyle(),
    ax=ax1
)
ax1.set_ylabel("Ozone (ug/m^3)", fontsize=11)
ax1.tick_params(axis="y")

ax2 = ax1.twinx()
sns.lineplot(
    data=pmDF,
    x=pmDF.index,
    y="pm10",
    linewidth=CUSTOM_GRAPH_HANDLES["pmDF"][1].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["pmDF"][1].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["pmDF"][1].get_linestyle(),
    ax=ax2,
)
sns.lineplot(
    data=pmDF,
    x=pmDF.index,
    y="pm2_5",
    linewidth=CUSTOM_GRAPH_HANDLES["pmDF"][2].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["pmDF"][2].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["pmDF"][2].get_linestyle(),
    ax=ax2
)
sns.lineplot(
    data=pmDF,
    x=pmDF.index,
    y="Dust",
    linewidth=CUSTOM_GRAPH_HANDLES["pmDF"][3].get_linewidth(),
    color=CUSTOM_GRAPH_HANDLES["pmDF"][3].get_color(),
    linestyle=CUSTOM_GRAPH_HANDLES["pmDF"][3].get_linestyle(),
    ax=ax2
)

ax2.set_ylabel("Particulate Matter (PPM)", fontsize=11)
ax2.tick_params(axis="y")
ax2.grid(False)

ax1.legend(handles=CUSTOM_GRAPH_HANDLES["pmDF"], title="Parameters", bbox_to_anchor=(1.02, 1,), loc = "upper left")

plt.title(
    "Suzhou Pollution Trends (2021 ~ 2026)",
    fontweight="bold",
    fontsize=14,
    pad=15
)

fig.tight_layout()

plt.show()



#  NOTE: solarDF DONE
solarDF = HourlyHistAQdf[solarColsDict["Air Quality"].keys()].resample("ME").agg(solarColsDict["Air Quality"])

sns.lineplot(data=solarDF, dashes=False, linewidth=2)

plt.title(
    "Suzhou Solar Visibility Trends (2021 ~ 2026)",
    fontsize = 14,
    fontweight = "bold",
    pad = 15
)

plt.xlabel("Time in Years", fontsize = 11)
plt.ylabel("Dimensionless", fontsize = 11)
plt.legend(title="Parameters", bbox_to_anchor=(1.02, 1), loc = "upper left")

plt.tight_layout()

plt.show()
