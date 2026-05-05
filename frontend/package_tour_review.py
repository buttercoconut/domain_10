# frontend/package_tour_review.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Review a Booking")

booking_id = st.number_input("Booking ID", min_value=1)
review_text = st.text_area("Review")
rating = st.slider("Rating", min_value=1, max_value=5, value=5)

if st.button("Submit Review"):
    payload = {"booking_id": booking_id, "review": review_text, "rating": rating}
    # Assume review endpoint exists
    resp = requests.post(f"{BASE_URL}/reviews/", json=payload)
    if resp.status_code == 201:
        st.success("Review submitted!")
    else:
        st.error(f"Failed to submit review: {resp.text}")
