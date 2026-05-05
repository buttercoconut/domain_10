# frontend/package_tour_contact.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Contact Us")

name = st.text_input("Name")
email = st.text_input("Email")
message = st.text_area("Message")

if st.button("Send"):
    payload = {"name": name, "email": email, "message": message}
    resp = requests.post(f"{BASE_URL}/contact/", json=payload)
    if resp.status_code == 201:
        st.success("Message sent")
    else:
        st.error("Failed to send")
