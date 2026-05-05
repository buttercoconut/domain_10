# frontend/package_tour_create.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Create Package Tour")

name = st.text_input("Tour Name")
description = st.text_area("Description")
price = st.number_input("Price", min_value=0.0, step=0.01)

# Itinerary inputs
itineraries = []
if st.button("Add Itinerary"):
    itineraries.append({"day": 1, "activity": ""})

for idx, it in enumerate(itineraries):
    st.subheader(f"Itinerary {idx+1}")
    it["day"] = st.number_input("Day", min_value=1, value=it["day"], key=f"day_{idx}")
    it["activity"] = st.text_input("Activity", key=f"activity_{idx}")

if st.button("Create Tour"):
    payload = {
        "name": name,
        "description": description,
        "price": price,
        "itineraries": itineraries,
    }
    response = requests.post(f"{BASE_URL}/package_tours/", json=payload)
    if response.status_code == 201:
        st.success("Tour created successfully!")
    else:
        st.error(f"Failed to create tour: {response.text}")
