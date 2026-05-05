# frontend/package_tour_login.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    payload = {"username": username, "password": password}
    resp = requests.post(f"{BASE_URL}/login/", json=payload)
    if resp.status_code == 200:
        st.success("Logged in")
    else:
        st.error("Login failed")
