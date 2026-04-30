import streamlit as st
import pandas as pd
import numpy as np
import time

st.title("🩺 Vital Signs Dashboard (Live Dummy Data)")

# Initialize session state
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Time", "Heart Rate", "Temperature", "SpO2"])

# Create placeholders
metric_placeholder = st.empty()
chart_placeholder = st.empty()

# Generate new data
new_data = {
    "Time": pd.Timestamp.now(),
    "Heart Rate": np.random.randint(60, 100),
    "Temperature": np.random.uniform(36.5, 37.5),
    "SpO2": np.random.randint(95, 100)
}

# Append to dataset
st.session_state.data = pd.concat(
    [st.session_state.data, pd.DataFrame([new_data])],
    ignore_index=True
)

# Keep last 20 rows
st.session_state.data = st.session_state.data.tail(20)

# Display metrics
with metric_placeholder.container():
    col1, col2, col3 = st.columns(3)
    col1.metric("Heart Rate", f"{new_data['Heart Rate']} bpm")
    col2.metric("Temperature", f"{new_data['Temperature']:.1f} °C")
    col3.metric("SpO2", f"{new_data['SpO2']} %")

# Display chart
chart_placeholder.line_chart(st.session_state.data.set_index("Time"))

# Refresh every 1 second
time.sleep(1)
st.rerun()