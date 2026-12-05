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
        timestamps.append(datetime.datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S"))
        si_temp.append(float(row["temperature_si_c"]))
        humidity.append(float(row["humidity_percent"]))
        pressure.append(float(row["pressure_hpa"]))
        mpl_temp.append(float(row["temperature_mpl_c"]))

# Visualize data for atmospheric temperature
plt.plot (timestamps, si_temp)       # Plot x and y
plt.title("Atmospheric Temperature") # Title the graph
plt.xlabel("Time")                   # Label x axis
plt.ylabel("Temperature (C)")        # Label y axis
plt.grid(True)                       # Enable grid lines
plt.xticks(rotation=45)              # Rotate x-axis labels
plt.tight_layout()                   # Prevent labels being cut off
plt.show()                           # Display the graph
