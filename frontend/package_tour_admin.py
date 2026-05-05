# frontend/package_tour_admin.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Admin Panel")

# Create new tour
st.subheader("Create New Tour")
name = st.text_input("Name")
description = st.text_area("Description")
price = st.number_input("Price", min_value=0.0, step=0.01)

if st.button("Create Tour"):
    payload = {"name": name, "description": description, "price": price}
    resp = requests.post(f"{BASE_URL}/package_tours/", json=payload)
    if resp.status_code == 201:
        st.success("Tour created")
    else:
        st.error(f"Error: {resp.text}")

# Delete tour
st.subheader("Delete Tour")
delete_id = st.number_input("Tour ID to delete", min_value=1)
if st.button("Delete"):
    resp = requests.delete(f"{BASE_URL}/package_tours/{delete_id}")
    if resp.status_code == 200:
        st.success("Deleted")
    else:
        st.error(f"Error: {resp.text}")
