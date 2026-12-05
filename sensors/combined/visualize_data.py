import csv
import matplotlib.pyplot as plt
import datetime

# Creating empty lists for each sensor
timestamps = []
si_temp = []
humidity = []
pressure = []
mpl_temp = []

# Opening CSV file in read mode
with open("combined_atmospheric_data.csv", "r") as file:
    reader = csv.DictReader(file) # Initializing a csv.DictReader

    for row in reader: # Iterates through each row
        timestamps.append(row["timestamp"])
        si_temp.append(float(row["temperature_si_c"]))
        humidity.append(float(row["humidity_percent"]))
        pressure.append(float(row["pressure_hpa"]))
        mpl_temp.append(float(row["temperature_mpl_c"]))

# Print completed lists
print(timestamps)
print(si_temp)
print(humidity)
print(pressure)
print(mpl_temp)
