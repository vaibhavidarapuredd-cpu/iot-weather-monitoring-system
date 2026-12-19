
import os
import pandas as pd
import streamlit as st
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="IoT Weather Monitoring",
    page_icon="🌦️",
    layout="wide"
)

# Automatically refresh every 5 seconds
st_autorefresh(
    interval=5000,
    key="weather_refresh"
)

# ==========================================
# 2. FIND CSV FILE
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

possible_paths = [
    os.path.join(BASE_DIR, "Data", "weather_data.csv"),
    os.path.join(BASE_DIR, "code", "Data", "weather_data.csv"),
    os.path.join(BASE_DIR, "..", "Data", "weather_data.csv")
]

DATA_FILE = next(
    (path for path in possible_paths if os.path.exists(path)),
    None
)

# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("🌦️ IoT Weather Monitoring Dashboard")

st.caption(
    "ESP8266-inspired Weather Monitoring System | "
    "Real-Time Simulated Sensor Data"
)

st.divider()

# ==========================================
# 4. LOAD SENSOR DATA
# ==========================================

if DATA_FILE is None:
    st.error("Weather data file not found!")
    st.write("Checked locations:", possible_paths)
    st.stop()

try:
    df = pd.read_csv(DATA_FILE)

    required_columns = [
        "Timestamp",
        "Temperature_C",
        "Humidity_Percent",
        "Pressure_hPa",
        "Light",
        "Rain"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        st.error(f"Missing CSV columns: {missing}")
        st.stop()

    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"],
        errors="coerce"
    )

    numeric_columns = [
        "Temperature_C",
        "Humidity_Percent",
        "Pressure_hPa"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    df = df.dropna(
        subset=["Timestamp"] + numeric_columns
    )

    df = df.sort_values("Timestamp")

    if df.empty:
        st.warning("No valid sensor records found.")
        st.stop()

except Exception as e:
    st.error(f"Error loading sensor data: {e}")
    st.stop()

# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

st.sidebar.success("Sensor data connected")

st.sidebar.metric(
    "Total Sensor Records",
    len(df)
)

st.sidebar.write(
    "Last update: " +
    df["Timestamp"].iloc[-1].strftime("%H:%M:%S")
)

if st.sidebar.button("🔄 Refresh Now"):
    st.rerun()

st.sidebar.divider()

st.sidebar.caption(
    "IoT Weather Monitoring Project"
)

st.sidebar.caption(
    "Data source: Simulated sensors"
)

# ==========================================
# 6. CURRENT WEATHER READINGS
# ==========================================

latest = df.iloc[-1]

st.subheader("📡 Current Weather Readings")

c1, c2, c3 = st.columns(3)

c1.metric(
    "🌡️ Temperature",
    f"{latest['Temperature_C']:.2f} °C"
)

c2.metric(
    "💧 Humidity",
    f"{latest['Humidity_Percent']:.2f} %"
)

c3.metric(
    "🌬️ Pressure",
    f"{latest['Pressure_hPa']:.2f} hPa"
)

c4, c5 = st.columns(2)

c4.metric(
    "💡 Light",
    str(latest["Light"])
)

c5.metric(
    "🌧️ Rain Status",
    str(latest["Rain"])
)

st.divider()

# ==========================================
# 7. WEATHER ALERTS
# ==========================================

st.subheader("🚨 Weather Alerts")

alerts = []

if latest["Temperature_C"] >= 35:
    alerts.append("🔥 High temperature detected!")

if latest["Humidity_Percent"] >= 80:
    alerts.append("💧 High humidity detected!")

if str(latest["Rain"]).strip().lower() == "detected":
    alerts.append("🌧️ Rain detected!")

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success("Weather conditions are normal.")

st.divider()

# ==========================================
# 8. WEATHER TREND CHARTS
# ==========================================

st.subheader("📊 Weather Trends")

fig_temp = px.line(
    df,
    x="Timestamp",
    y="Temperature_C",
    title="🌡️ Temperature Monitoring",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(
    fig_temp,
    width="stretch"
)

fig_humidity = px.line(
    df,
    x="Timestamp",
    y="Humidity_Percent",
    title="💧 Humidity Monitoring",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(
    fig_humidity,
    width="stretch"
)

fig_pressure = px.line(
    df,
    x="Timestamp",
    y="Pressure_hPa",
    title="🌬️ Atmospheric Pressure Monitoring",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(
    fig_pressure,
    width="stretch"
)

st.divider()

# ==========================================
# 9. SENSOR DATA TABLE
# ==========================================

st.subheader("📋 Sensor Data Records")

st.dataframe(
    df.sort_values(
        "Timestamp",
        ascending=False
    ),
    width="stretch",
    hide_index=True
)

# ==========================================
# 10. DOWNLOAD DATA
# ==========================================

st.subheader("📥 Download Weather Data")

csv_data = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Sensor Data CSV",
    data=csv_data,
    file_name="weather_data.csv",
    mime="text/csv"
)

# ==========================================
# 11. PROJECT FOOTER
# ==========================================

st.divider()

st.success(
    "IoT Weather Monitoring Dashboard loaded successfully!"
)

st.caption(
    "Developed using Python | Streamlit | Pandas | Plotly"
)

st.caption(
    "ESP8266-inspired simulated IoT sensor monitoring system"
)
