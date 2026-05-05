# frontend/package_tour_booking.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Book a Package Tour")

# Fetch tours
response = requests.get(f"{BASE_URL}/package_tours/")
if response.status_code != 200:
    st.error("Failed to load tours")
    st.stop()

tours = response.json()

tour_id = st.selectbox("Select Tour", [t["id"] for t in tours], format_func=lambda x: next(t["name"] for t in tours if t["id"] == x))
user_id = st.number_input("User ID", min_value=1)

if st.button("Book"):
    payload = {"user_id": user_id, "package_tour_id": tour_id}
    # Assume booking endpoint exists
    resp = requests.post(f"{BASE_URL}/bookings/", json=payload)
    if resp.status_code == 201:
        st.success("Booking successful!")
    else:
        st.error(f"Booking failed: {resp.text}")
