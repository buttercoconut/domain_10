# frontend/package_tour_dashboard.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Package Tour Dashboard")

# Fetch stats
stats_resp = requests.get(f"{BASE_URL}/stats/")
if stats_resp.status_code == 200:
    stats = stats_resp.json()
    st.metric(label="Total Tours", value=stats.get("total_tours", 0))
    st.metric(label="Total Bookings", value=stats.get("total_bookings", 0))
    st.metric(label="Total Revenue", value=f"${stats.get("total_revenue", 0):,.2f}")
else:
    st.error("Failed to load stats")

# Recent bookings
bookings_resp = requests.get(f"{BASE_URL}/bookings/recent")
if bookings_resp.status_code == 200:
    bookings = bookings_resp.json()
    st.subheader("Recent Bookings")
    for b in bookings:
        st.write(f"Booking {b['id']} - Tour {b['package_tour']['name']} - User {b['user_id']}")
else:
    st.error("Failed to load recent bookings")
