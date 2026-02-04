
import streamlit as st
import requests

st.set_page_config(page_title="Signup App")

st.title("Signup Form (Python Only)")

username = st.text_input("Username")
email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Signup"):
    if username and email and password:
        data = {
            "username": username,
            "email": email,
            "password": password
        }
        response = requests.post("http://127.0.0.1:8000/signup", json=data)
        st.success(response.json()["message"])
    else:
        st.error("All fields are required")
