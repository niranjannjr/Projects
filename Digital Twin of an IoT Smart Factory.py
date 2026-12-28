
import streamlit as st
import random
import pandas as pd

st.title("IoT Smart Factory Digital Twin")

if "data" not in st.session_state:
    st.session_state.data = []

if st.button("Generate Sensor Data"):
    temp = round(random.uniform(40, 100), 2)
    vibration = round(random.uniform(1, 8), 2)
    pressure = round(random.uniform(2, 10), 2)

    status = "ALERT" if temp > 85 or vibration > 6 else "NORMAL"

    st.session_state.data.append({
        "Temperature": temp,
        "Vibration": vibration,
        "Pressure": pressure,
        "Status": status
    })

if st.session_state.data:
    df = pd.DataFrame(st.session_state.data)

    latest = df.iloc[-1]

    st.metric("Temperature", f"{latest['Temperature']} °C")
    st.metric("Vibration", latest["Vibration"])
    st.metric("Pressure", latest["Pressure"])

    if latest["Status"] == "ALERT":
        st.error("Machine Failure Risk Detected!")
    else:
        st.success("Machine Operating Normally")

    st.line_chart(df[["Temperature", "Vibration"]])
    st.dataframe(df)
