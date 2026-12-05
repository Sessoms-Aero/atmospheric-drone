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

plt.figure(figsize=(10, 12))         # Set figure size
plt.subplot(3, 1, 1)                 # Display multiple graphs

# Atmospheric temperature
plt.plot(timestamps, si_temp, label="Si7021")       # Plot x and y
plt.plot(timestamps, mpl_temp, label="MPL115a2")
plt.title("Atmospheric Temperature")                # Title the graph
plt.xlabel("Time")                                  # Label x axis
plt.ylabel("Temperature (C)")                       # Label y axis
plt.grid(True)                                      # Enable grid lines
plt.xticks(rotation=45)                             # Rotate x-axis labels
plt.legend()                                        # Display the legend

# Atmospheric humidity
plt.subplot(3, 1, 2)

plt.plot(timestamps, humidity)
plt.title("Atmospheric Humidity")
plt.xlabel("Time")
plt.ylabel("Humidity (%)")
plt.grid(True)
plt.xticks(rotation=45)

# Atmospheric pressure
plt.subplot(3, 1, 3)

plt.plot(timestamps, pressure)
plt.title("Atmospheric Pressure")
plt.xlabel("Time")
plt.ylabel("Pressure (hPa)")
plt.grid(True)
plt.xticks(rotation=45)

# Display the graphs
plt.tight_layout(h_pad=3.0)
plt.show()
