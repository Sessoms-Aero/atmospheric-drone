import csv
import matplotlib.pyplot as plt
import datetime
from pathlib import Path

# Creating empty lists for each sensor
timestamps = []
si_temp = []
humidity = []
pressure = []
mpl_temp = []

# Find available CSV files
data_dir = Path("data")
sessions = list(data_dir.glob("*.csv"))

# Display available recordings
print("Available atmospheric recordings:")

for number, session in enumerate(sessions, start=1):
    print(f"{number}. {session.name}")

try:
    # Let user select a recording
    selection = int(input("Choose file (enter number): "))
except ValueError:
    # Print message if invalid input
    raise SystemExit("You need to select a valid number.")

# Validate selection
if not 1 <= selection <= len(sessions):
    raise SystemExit("You need to select a valid number.")

# Retrieve selected file
selected_file = sessions[selection - 1]

# Open selected CSV file in read mode
with open(selected_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        timestamps.append(datetime.datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S"))
        si_temp.append(float(row["temperature_si_c"]))
        humidity.append(float(row["humidity_percent"]))
        pressure.append(float(row["pressure_hpa"]))
        mpl_temp.append(float(row["temperature_mpl_c"]))

# Set figure size
plt.figure(figsize=(10, 12))

# Atmospheric temperature
plt.subplot(3, 1, 1)
plt.plot(timestamps, si_temp, label="SI7021")
plt.plot(timestamps, mpl_temp, label="MPL115A2")
plt.title("Atmospheric Temperature")
plt.xlabel("Time")
plt.ylabel("Temperature (C)")
plt.grid(True)
plt.xticks(rotation=45)
plt.legend()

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
