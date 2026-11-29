import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df_collected = pd.read_csv(r"C:\Users\Bikas-Pc\Desktop\data from aug15 to sep 15\averaged data.csv")
df_website = pd.read_csv(r"C:\Users\Bikas-Pc\Desktop\data from aug15 to sep 15\meteostat_aug15_sep15.csv")

#making datetime columns:
df_collected["DateTime"] = pd.to_datetime(df_collected["Date"] + " " + df_collected["Time"])
df_website["DateTime"] = pd.to_datetime(df_website["time"])
print(df_collected.columns)
print(df_website.columns)

#merge on matching times
data = pd.merge(df_collected[["DateTime","Temperature(C)","Humidity(%)"]],df_website[["DateTime","temp","rhum"]],on = "DateTime")
print(data)

#making clear column names
data.columns = ["DateTime","Temp_collected","Hum_collected","Temp_website","Hum_website"]
print(data.columns)

#Descriptive statistics

dis_stat = data.drop(columns = "DateTime").describe()
print(dis_stat.round(2))

#correlation analysis

correlation  = data.drop(columns = "DateTime").corr().round(2)
print(correlation)

# error analysis
#1. calculate errors
data["Temp_error"] = data["Temp_collected"]-data["Temp_website"]
data["Hum_error"] = data["Hum_collected"] - data["Hum_website"]

#2 Bias (mean error)
temp_bias = data["Temp_error"].mean()
hum_bias = data["Hum_error"].mean()

print("Temperature bias: ",round(temp_bias,2),"C")
print("Humidity bias: ",round(hum_bias,2),"%")

#3 Mean absolute error(MAE):
temp_mae = data["Temp_error"].abs().mean()
hum_mae = data["Hum_error"].abs().mean()

print("Temperature MAE: ",round(temp_mae,2),"C")
print("Humidity MAE: ",round(hum_mae,2),"%")

#4 root mean square error (RMSE)
temp_rmse = np.sqrt((data["Temp_error"] **2).mean())
hum_rmse = np.sqrt((data["Hum_error"] **2).mean())
print("Temperature RMSE: ",round(temp_rmse,2),"C")
print("Humidity RMSE: ",round(hum_rmse,2),"%")

#comparision plot
#1. Tempreature: collected vs website.

plt.figure(figsize = (12,5))
plt.plot(data["DateTime"],data["Temp_collected"],label = "collected")
plt.plot(data["DateTime"],data["Temp_website"],label = "website")
plt.title("Temperature : Collected vs Website")
plt.xlabel("Date")
plt.ylabel("Temperature(C)")
plt.legend()
plt.show()

#2 Humidity: collected vs website
plt.figure(figsize = (12,5))
plt.plot(data["DateTime"],data["Hum_collected"],label = "collected")
plt.plot(data["DateTime"],data["Hum_website"],label = "website")
plt.title("Humidity : Collected vs Website")
plt.xlabel("Date")
plt.ylabel("Humidity(%)")
plt.legend()
plt.show()

#impact Analysis
#High temperature events
threshold = 30
high = data["Temp_collected"].where(data["Temp_collected"]>threshold)

plt.figure(figsize = (12,5))
plt.plot(data["DateTime"],data["Temp_collected"],label = "Temperature")
plt.plot(data["DateTime"],high,label = "High Temp")
plt.title("High Temperature Events")
plt.xlabel("Date")
plt.ylabel("Temperature(C)")
plt.legend()
plt.xticks(rotation = 45)
plt.show()

#impact analysis : Thermal comfort (Thom's Discomfort index)
data["DI_collected"] = data["Temp_collected"] - 0.55 * (1 - 0.01 * data["Hum_collected"]) * (data["Temp_collected"] - 14.5)
data["DI_website"] = data["Temp_website"] - 0.55 * (1- 0.01 * data["Hum_website"]) * (data["Temp_website"]- 14.5)

#comfort categories
bins = [-100 , 21, 24, 27, 29, 32, 100]
labels = ["No discomfort", "Under 50% discomfort", "Over 50% discomfort", "Most discomfort","Severe stress", "Medical emergency"]
data["DI_class_collected"] = pd.cut(data["DI_collected"], bins = bins, labels = labels)
data["DI_class_website"] = pd.cut(data["DI_website"],bins = bins, labels = labels)

print("Arduino:")
print(data["DI_class_collected"].value_counts().sort_index())
print("Meteostat:")
print(data["DI_class_website"].value_counts().sort_index())

#graph: discomfort categories Arduino vs Meteostat
arduino_counts = data["DI_class_collected"].value_counts().sort_index()
website_counts = data["DI_class_website"].value_counts().sort_index()

#keep only the first three categories (others are zero)
arduino_counts = arduino_counts[:3]
website_counts = website_counts[:3]

x = np.arange(len(arduino_counts))
plt.figure(figsize = (10,5))
plt.bar(x - 0.2, arduino_counts, width = 0.4, label = "Arduino")
plt.bar(x + 0.2, website_counts, width = 0.4, label = "Meteostat")
plt.xticks(x, arduino_counts.index)
plt.title("Thermal Comfort Categories (Discomfort Index)")
plt.xlabel("Category")
plt.ylabel("Number of hours")
plt.legend()
plt.show()

# Anomalies: Three sigma rule on the error

#Temperature anomalies
temp_mean = data["Temp_error"].mean()
temp_std = data["Temp_error"].std()
temp_lower = temp_mean - 3 * temp_std
temp_upper = temp_mean + 3 * temp_std
temp_anomalies = data[(data["Temp_error"] < temp_lower) | (data["Temp_error"] > temp_upper)]

print (temp_anomalies)

print("Temp anomalies : ", len(temp_anomalies))

plt.figure(figsize = (12,5))
plt.plot(data["DateTime"],data["Temp_collected"], label = "Arduino")
plt.plot(data["DateTime"],data["Temp_website"], label = "Meteostat")
plt.scatter(temp_anomalies["DateTime"], temp_anomalies["Temp_collected"],color= "black",label = "Anomaly",zorder = 3)
plt.title("Temperature Anomalies")
plt.xlabel("Date")
plt.ylabel("Temperature (C)")
plt.legend()
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

# Humidity anomalies
hum_mean = data["Hum_error"].mean()
hum_std = data["Hum_error"].std()
hum_lower = hum_mean - 3 * hum_std
hum_upper = hum_mean + 3 * hum_std
hum_anomalies = data[(data["Hum_error"] < hum_lower) | (data["Hum_error"] > hum_upper)]
print(hum_anomalies)

print("Hum anomalies : ",len(hum_anomalies))

plt.figure(figsize = (12,5))
plt.plot(data["DateTime"],data["Hum_collected"],label = "Arduino")
plt.plot(data["DateTime"],data["Hum_website"],label = "Meteostat")
plt.scatter(hum_anomalies["DateTime"],hum_anomalies["Hum_collected"],color = "black", label = "Anomaly", zorder = 3)
plt.title("Humidity Anomalies")
plt.xlabel("Date")
plt.ylabel("Humidity (%)")
plt.legend()
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()
