# frontend/package_tour_terms.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("Terms of Service")

terms_resp = requests.get(f"{BASE_URL}/terms/")
if terms_resp.status_code == 200:
    terms = terms_resp.text
    st.write(terms)
else:
    st.error("Failed to load terms")
