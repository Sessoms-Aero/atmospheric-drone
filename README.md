# Atmospheric Monitoring Drone

An electrical engineering project exploring atmospheric monitoring through environmental sensing, computer vision, and embedded computing.

## Project Objectives

- Collect and analyze atmospheric sensor measurements.
- Develop real-time computer vision software.
- Detect clouds and estimate cloud coverage.
- Integrate environmental sensing with visual atmospheric analysis.
- Explore future integration into an aerial monitoring platform.

## Hardware

### Environmental Sensing
- Raspberry Pi 5
- SI7021 temperature and humidity sensor
- MPL115A2 pressure and temperature sensor
- Breadboard and jumper wires

### Computer Vision
- NVIDIA Jetson Orin Nano
- Raspberry Pi Camera Module v2 NoIR (IMX219)

## Current Capabilities

- I2C communication with multiple sensors.
- Configurable sampling intervals and recording durations.
- Sampling interval compensation using monotonic time.
- Graceful termination using keyboard interrupt handling.
- Timestamped, session-specific CSV data collection.
- Automatic data directory creation.
- Interactive recording selection with input validation.
- Temperature, humidity, and pressure visualization.

## Sensor Wiring

Both environmental sensors share the Raspberry Pi's I2C bus.

| Raspberry Pi Pin | Function | SI7021 | MPL115A2 |
|---|---|---|---|
| 1 | 3.3V | VIN | VDD |
| 3 | SDA | SDA | SDA |
| 5 | SCL | SCL | SCL |
| 6 | Ground | GND | GND |

### I2C Addresses

- SI7021: `0x40`
- MPL115A2: `0x60`

## Installation

Clone the repository:

```bash
git clone https://github.com/Sessoms-Aero/atmospheric-drone.git
cd atmospheric-drone
```

Install system dependencies:

```bash
sudo apt install python3-venv python3-pip i2c-tools
```

Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Enable I2C using `sudo raspi-config`, then verify sensor communication:

```bash
i2cdetect -y 1
```

## Data Collection

From the project root, activate the virtual environment and navigate to the combined sensor directory:

```bash
source .venv/bin/activate
cd sensors/combined
python combined_logger.py
```

The sampling interval and recording duration can be configured within `combined_logger.py`.

Each recording creates a separate timestamped CSV file inside the `data/` directory.

## Data Visualization

From the same directory and an active virtual environment, run:

```bash
python visualize_data.py
```

Select a recording from the numbered menu to generate temperature, humidity, and atmospheric pressure graphs. The program requires a graphical display to show the graphs.

## Experimental Validation

On December 17, 2026, a ten-minute indoor environmental monitoring experiment was conducted using a two-second sampling interval.

| Metric | Result |
|---|---|
| Recorded measurements | 300 |
| First-to-last sample duration | 598 seconds |
| Recorded timestamp interval | 2 seconds |
| Missing CSV values | 0 |

The experiment demonstrated reliable data collection, storage, and visualization.

A room fan was introduced during the experiment without producing a pronounced change in the recorded measurements.

Sensor accuracy has not yet been independently calibrated. Temperature differences between sensors and pressure fluctuations require further investigation.

## Development Roadmap

- [x] Environmental sensor integration
- [x] Combined atmospheric data logging
- [x] Configurable sampling and recording duration
- [x] Graceful program termination
- [x] Session-based data storage
- [x] Interactive data visualization
- [x] Sustained data collection testing
- [ ] Live camera acquisition on Jetson Orin Nano
- [ ] OpenCV image processing
- [ ] Cloud detection and coverage estimation
- [ ] Environmental and visual data integration

## Technologies

Python, OpenCV, GStreamer, Linux, I2C, Adafruit CircuitPython libraries, Matplotlib, and embedded systems.
