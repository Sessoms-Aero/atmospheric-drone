import board
import busio
import adafruit_si7021 as si
import adafruit_mpl115a2 as mpl
import time
from datetime import datetime
import csv
from pathlib import Path

# Initializes I2C
i2c = busio.I2C(board.SCL, board.SDA) # Identifies the GPIO pins

# Initializing sensors
humidity_sensor = si.SI7021(i2c)
pressure_sensor = mpl.MPL115A2(i2c)

sensor_int_time = 2   # Set sampling interval for sensors (s)
sensor_end_time = 600 # Set how long the sensors are recording (s)

start_time = time.monotonic() # Record the time when program starts
elapsed_time = 0              # Set starting value for elapsed time

# Store current data and time
session_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# Store unique filename for each session
filename = f"atmospheric_{session_timestamp}.csv"

# Store results in dedicated folder
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)
file_path = data_dir / filename

try:
    # Open CSV file
    with open(file_path, "x", newline="") as file:

        # Initialize CSV writer
        writer = csv.writer(file)

        # Sets header
        if file.tell() == 0:
            writer.writerow(["timestamp", "temperature_si_c", "humidity_percent", "pressure_hpa", "temperature_mpl_c"])

	# Display both temperature, humidity and pressure values
        while elapsed_time <= sensor_end_time:
            processing_time = time.monotonic() # Begins starting time for when loop starts before processing further lines

            temp_si = humidity_sensor.temperature	                 # Holds value for temperature (SI7021)
            humid = humidity_sensor.relative_humidity                # Holds value for humidity
            pres = pressure_sensor.pressure                          # Holds value for pressure 
            temp_mpl = pressure_sensor.temperature                   # Holds value for temperature (MPL115A2)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # Holds value for time

            # Print out each value
            print(timestamp)
            print(f"Temperature (SI7021): {temp_si:.2f} C")
            print(f"Humidity: {humid:.2f} %")
            print(f"Pressure: {pres:.2f} hPa")
            print(f"Temperature (MPL115A2): {temp_mpl:.2f} C")

            writer.writerow([timestamp, temp_si, humid, pres, temp_mpl]) # Writes new data to CSV file
            file.flush()                                                 # Flushes buffered data

            processing_time = time.monotonic() - processing_time  # Calculates time it took the process previous lines in loop
            time.sleep(max(0, sensor_int_time - processing_time)) # Waits for how long sensor_int_time is set to
            elapsed_time = time.monotonic() - start_time          # Records how much time has elapsed

except KeyboardInterrupt:
    # Print message if interrupted
    print("\nSensor data stopped")

else:
    # Print message when completed
    print("Sensor data finished")
