# frontend/package_tour_payment.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Pay for Booking")

booking_id = st.number_input("Booking ID", min_value=1)
amount = st.number_input("Amount", min_value=0.0, step=0.01)

if st.button("Pay"):
    payload = {"booking_id": booking_id, "amount": amount}
    # Assume payment endpoint exists
    resp = requests.post(f"{BASE_URL}/payments/", json=payload)
    if resp.status_code == 201:
        st.success("Payment successful!")
    else:
        st.error(f"Payment failed: {resp.text}")
