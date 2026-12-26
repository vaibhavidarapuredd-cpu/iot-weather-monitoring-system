# 🌦️ IoT Weather Monitoring System

An IoT-inspired weather monitoring dashboard developed using Python and Streamlit.

## 📌 About the Project

This project demonstrates an IoT-based weather monitoring system inspired by the ESP8266 NodeMCU platform.

It displays environmental parameters using simulated sensor data through an interactive dashboard.

## ✨ Features

- Temperature monitoring
- Humidity monitoring
- Atmospheric pressure monitoring
- Light condition detection using LDR sensor
- Rain detection
- Interactive dashboard
- Historical weather graphs
- CSV data storage
- Sensor data refresh

## 🛠️ Technologies

- Python
- Streamlit
- Pandas
- Plotly
- CSV
- ESP8266 (inspired architecture)

## 📂 Project Structure

```text
iot-weather-monitoring-system/
│
├── code/
│   ├── app.py
│   ├── weather_simulator.py
│   └── Data/
│       ├── weather_data.csv
│       ├── docs/
│       └── Images/
│
└── README.md
```

## 📊 Sensors Used

| Sensor | Function |
|---|---|
| DHT11 | Temperature and Humidity |
| BMP180 | Atmospheric Pressure |
| LDR | Light condition detection |
| Rain Sensor | Rain Detection |

## ▶️ How to Run

1. Install Python.
2. Install dependencies:

```bash
pip install streamlit pandas plotly
```

3. Open the `code` folder in VS Code terminal.
4. Run:

```bash
streamlit run app.py
```

5. Open the localhost URL in your browser.

## 🔮 Future Enhancements

- Real-time ESP8266 integration
- Blynk IoT cloud connectivity
- Live sensor monitoring
- Weather alerts
- Remote monitoring

## 👩‍💻 Author

**Vaibhavi Darapureddy**

B.Tech – Electronics and Communication Engineering

---

*This project currently uses simulated sensor readings. Physical hardware integration is planned as a future enhancement.*
