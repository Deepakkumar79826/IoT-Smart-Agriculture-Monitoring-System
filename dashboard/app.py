# dashboard/app.py

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    layout="wide"
)

st.title(
    "🌱 IoT Smart Agriculture Dashboard"
)

try:

    df = pd.read_csv(
        "data/agriculture_data.csv"
    )

    if len(df) == 0:
        st.warning("No Data Available")
        st.stop()

    latest = df.iloc[-1]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest['humidity']} %"
    )

    col3.metric(
        "Soil Moisture",
        f"{latest['soil_moisture']} %"
    )

    col4.metric(
        "Water Level",
        f"{latest['water_level']} %"
    )

    st.subheader(
        "Temperature Trend"
    )

    st.line_chart(
        df["temperature"]
    )

    st.subheader(
        "Humidity Trend"
    )

    st.line_chart(
        df["humidity"]
    )

    st.subheader(
        "Soil Moisture Trend"
    )

    st.line_chart(
        df["soil_moisture"]
    )

    st.subheader(
        "Recent Records"
    )

    st.dataframe(
        df.tail(20)
    )

except Exception as e:

    st.error(
        f"Error: {e}"
    )