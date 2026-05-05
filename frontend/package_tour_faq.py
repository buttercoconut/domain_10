# frontend/package_tour_faq.py
import streamlit as st
import requests

BASE_URL = "http://localhost:8000"

st.title("FAQ")

faq_resp = requests.get(f"{BASE_URL}/faq/")
if faq_resp.status_code == 200:
    faqs = faq_resp.json()
    for q in faqs:
        st.subheader(q["question"])
        st.write(q["answer"])
else:
    st.error("Failed to load FAQ")
