# DHT 11 Temperature and Humidity Data Logger

Author: Bikas Sunar

Project : Thesis

Language : Python and Arduino C++

# Project description
This project is for collecting real-time temperature and humidity data from DHT 11 sensor using Arduino mega2560.  the Arduino sends the data from serial communication and the python script running on a PC,
logs the data into csv files with current date and time. Each data is collected with the frequency of 20s time period.

# files in the project
1)" dht11SensorCode.ino "
  Arduino code does:
  - reads humidity and temperature from DHT11 sensor
  - sends the data via serial communication
  - outputs data every 20 second

2) " env_mont.py"
   Python code does:
   - Reads serial data from COM3 (port can be changed, depending on the port Arduino is connected).
   - adds date and time
   - stores data into csv files.
3) " dataanalysis.py"
   - Uses pandas, numpy and matplotlib to analyse the data.

   - Loads hourly datasets for 15 August to 15 September 2026 of both Arduino and Meteostat. ("averaged data.csv") and the Meteostat data for station 11520 Praha-Libus ("meteostat_aug15_sep15.csv")

4)  Converts the date and time columns to DateTime ad merges the two datasets on matching hours (768) hours.

   -Calculates descriptive statistics and the correlation matrix of all for variables.

   - Error analysis: bias, mean absolute error (MAE) and root mean square error (RMSE) of the Arduino values minus the Meteostat values.
   - Plots temperature and humidity from both sources over time.
   - Impact analysis high temperature events 30 C and Thom's discomfort index with comfort classes.
   - Anomaly detection: the three-sigma rule on then error (an hour is an anomaly when its error is more than 3 standard deviations from the mean error). 



# Hardware requirements
- Arduino mega2560
- DHT11 sensor
- PC/Laptop

# software requirement
  -- for arduino --
- Arduino IDE
- DHT sensor library by Adafruit
# need to install library
    1. Open Arduino IDE  
    2. Go to **Sketch → Include Library → Manage Libraries**  
    3. Search for: `DHT sensor library`  
    4. Install:
     - **DHT sensor library (Adafruit)**
     - **Adafruit Unified Sensor** (dependency)

  --for python -- 
    - Python 3
    - addition python library (pyserial)
  # need to install pyserial
    pip install pyserial

  # for dataanalysis
   pip install pandas numpy matplotlib

## Dataset

The raw file "dht11_data_aug15_sep15.csv" is the raw reading collected from dht11 sensor, one row every 20 second.

"averaged data.csv" is the collected and averaged data from Arduino where as "meteostat_aug15_sep15.csv" is an hourly reference data from Meteostat, station 11520, which can be used for the data analysis


### Sensor Information
- Sensor model: DHT11
- Measured variables: Temperature and Relative Humidity
- Temperature unit: °C
- Humidity unit: %
- Measurement environment: outdoor (Prague)

### Sampling Details
- Sampling interval: 20 seconds
- Data format: CSV
- Timestamp: Recorded at the time of measurement

### File Description
Each CSV file represents an individual measurement session recorded by the
system. The files contain time-series data used for analysis and visualization
in this thesis.

### Reproducibility
The raw data can be reproduced by running the Arduino and Python scripts
provided in this repository.
  
