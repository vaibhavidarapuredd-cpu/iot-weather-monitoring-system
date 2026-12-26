
# 🌦️ IoT Weather Monitoring System

## 📌 Project Overview

An IoT-based weather monitoring project using NodeMCU ESP8266, environmental sensors, Python, and Streamlit.

The hardware component collects sensor readings and sends them to the Blynk IoT platform.

The Python-based dashboard currently uses simulated sensor data stored in a CSV file to display environmental readings and trends through Streamlit.

## 🎯 Objectives

- Monitor temperature and humidity.
- Measure atmospheric pressure.
- Light condition detection using LDR sensor
- Detect rainfall.
- Display sensor readings remotely.

## 🛠️ Components Used

| Component | Purpose |
|---|---|
| NodeMCU ESP8266 | Main controller |
| DHT11 | Temperature and humidity |
| BMP180 | Atmospheric pressure |
| LDR | Light condition detection |
| Rain Sensor | Rain detection |
| Blynk IoT | Remote monitoring |

## ⚙️ Technologies Used

- Embedded C / Arduino IDE
- ESP8266 Wi-Fi
- Blynk IoT Platform
- Sensor Interfacing

## 🔄 Working Principle

1. Sensors collect environmental data such as temperature, humidity, pressure, light condition, and rain status.
2. The NodeMCU ESP8266 reads the sensor values.
3. The ESP8266 connects to Wi-Fi.
4. Sensor readings are sent to the Blynk IoT platform.
5. Users can monitor the sensor readings remotely through the Blynk platform.
   
## 📊 Expected Output

- Temperature readings in °C.
- Humidity readings in percentage (%).
- Atmospheric pressure readings in hPa.
- Digital light condition status from the LDR sensor.
- Rain detection status from the rain sensor.
- Remote sensor monitoring through the Blynk IoT platform.
  
## 🚀 Future Improvements

- Add weather forecasting.
- Store historical sensor data.
- Add alerts for rainfall.
- Improve dashboard visualization.

## 📐 System Architecture

View the complete [System Architecture](architecture.md) documentation to understand the hardware and dashboard workflows.

## 👩‍💻 Author

Vaibhavi  
B.Tech – Electronics and Communication Engineering
