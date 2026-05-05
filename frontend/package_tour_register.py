# frontend/package_tour_register.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Register")

username = st.text_input("Username")
email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Register"):
    payload = {"username": username, "email": email, "password": password}
    resp = requests.post(f"{BASE_URL}/register/", json=payload)
    if resp.status_code == 201:
        st.success("Registered")
    else:
        st.error("Registration failed")
