# frontend/package_tour_app.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Package Tour Search")

# Search form
with st.form("search_form"):
    name = st.text_input("Tour Name")
    submit = st.form_submit_button("Search")

if submit:
    params = {}
    if name:
        params["name"] = name
    response = requests.get(f"{BASE_URL}/package_tours/", params=params)
    if response.status_code == 200:
        tours = response.json()
        for tour in tours:
            st.subheader(tour["name"])
            st.write(tour["description"])
            st.write(f"Price: {tour["price"]}")
            st.write("Itineraries:")
            for it in tour["itineraries"]:
                st.write(f"Day {it["day"]}: {it["activity"]}")
    else:
        st.error("Failed to fetch tours")
