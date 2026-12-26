
# System Architecture

This project consists of two separate workflows: hardware-based weather monitoring and a Python-based simulated dashboard.

## 1. Hardware Workflow

```text
DHT11 ─────┐
BMP180 ────┤
LDR ───────┼──> NodeMCU ESP8266 ──Wi-Fi──> Blynk IoT Platform
Rain Sensor┘
```

### Working
1. Sensors collect environmental data.
2. NodeMCU ESP8266 reads the sensor values.
3. ESP8266 connects to Wi-Fi.
4. Sensor readings are sent to the Blynk IoT platform.
5. Users can monitor readings remotely through Blynk.

## 2. Dashboard Workflow

```text
Python Weather Simulator
          |
          v
    weather_data.csv
          |
          v
  Streamlit Dashboard
          |
          v
 Charts, Metrics and Alerts
```

### Working
1. Python generates simulated weather readings.
2. Readings are stored in a CSV file.
3. Streamlit reads the CSV data.
4. The dashboard displays metrics, charts, and weather alerts.
5. The dashboard refreshes periodically to show updated simulated readings.

## Technologies Used

- NodeMCU ESP8266
- DHT11, BMP180, LDR and Rain Sensor
- Blynk IoT Platform
- Embedded C / Arduino IDE
- Python
- Pandas
- Streamlit
- Plotly
- CSV

## Note

The hardware workflow sends sensor readings to Blynk. The Streamlit dashboard currently uses simulated data from a CSV file and is not directly connected to the hardware.
