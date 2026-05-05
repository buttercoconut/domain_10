# frontend/package_tour_user.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("User Profile")

user_id = st.number_input("User ID", min_value=1)

if st.button("Load Profile"):
    resp = requests.get(f"{BASE_URL}/users/{user_id}")
    if resp.status_code == 200:
        user = resp.json()
        st.write(user)
    else:
        st.error("User not found")
