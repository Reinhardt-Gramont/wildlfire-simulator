from pathlib import Path

import streamlit as st


SIMULATOR_FILE = Path(__file__).with_name("3D Wildfire Simulator.html")

st.set_page_config(
    page_title="3D Wildfire Simulator",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.iframe(
    SIMULATOR_FILE,
    height=900,
    alt="Interactive 3D wildfire simulator",
)
