# frontend/package_tour_settings.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Settings")

# Example setting: notification preference
notify = st.checkbox("Enable notifications")

if st.button("Save Settings"):
    payload = {"notifications": notify}
    resp = requests.put(f"{BASE_URL}/settings/", json=payload)
    if resp.status_code == 200:
        st.success("Settings saved")
    else:
        st.error("Failed to save")
