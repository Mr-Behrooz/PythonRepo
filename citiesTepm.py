import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


cities = ["Tehran", "Shiraz", "Isfahan", "Zanjan", "Ardebil", "Mashhad"]
days = 30
rowNumber = range(1, 31)

data = []

for city in cities:
    temp = np.random.uniform(15, 40, size=days)
    humidity = np.random.uniform(20, 80, size=days)
    rainfall = np.random.uniform(0, 50, size=days)

    city_data = pd.DataFrame({
        "rowNumber": rowNumber,
        "City": city,
        "Temp": temp,
        "Humidity": humidity,
        "Rainfall": rainfall
    })

    data.append(city_data)

df = pd.concat(data, ignore_index=True)
pd.set_option('display.max_rows', None)

average = df.groupby("City")[["Temp", "Humidity", "Rainfall"]].mean()

#print(average)

hottestCity = average["Temp"].idxmax()
hottestValue = average["Temp"].max()


coldesCity = average["Temp"].idxmin()
coldesValue = average["Temp"].min()

#print("Hottest City:", hottestCity, "=>", hottestValue)
#print("Coldest City:", coldesCity, "=>", coldesValue)

rainOver10Mil = df[df["Rainfall"] > 10]

rain_days_count = rainOver10Mil.groupby("City")["Rainfall"].count()

print(rain_days_count)

isfahan_df = df[df["City"] == "Isfahan"]
plt.figure(figsize=(10, 15))
plt.scatter(isfahan_df["Temp"], isfahan_df["Humidity"])
plt.xlabel("Temperature")
plt.ylabel("Humidity")
plt.title("Temperature vs Humidity - Isfahan")
plt.grid(True)
plt.show()

# print(df)