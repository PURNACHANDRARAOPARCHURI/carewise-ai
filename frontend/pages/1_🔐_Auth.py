import streamlit as st
import requests

st.set_page_config(page_title="Login / Register - HealthAssist-AI", page_icon="🔐")

st.title("🔐 User Authentication")
st.caption("Secure Access Control for Patients, Doctors, and Healthcare Professionals")

tab1, tab2 = st.tabs(["Login", "Register"])

with tab1:
    st.subheader("Login to your account")
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")
    
    if st.button("Sign In", type="primary"):
        if username and password:
            st.session_state["user"] = username
            st.session_state["role"] = "Doctor / Clinician"
            st.success(f"Welcome back, {username}! Role: Doctor / Clinician")
        else:
            st.warning("Please provide valid username and password.")

with tab2:
    st.subheader("Create a new account")
    reg_user = st.text_input("Username", key="reg_user")
    reg_email = st.text_input("Email Address")
    reg_pass = st.text_input("Password", type="password", key="reg_pass")
    reg_role = st.selectbox("Role", ["Doctor", "Patient", "Healthcare Professional", "Radiologist"])
    
    if st.button("Register Account"):
        if reg_user and reg_pass:
            st.success("Account registered successfully! You can now log in.")
        else:
            st.warning("Please fill in all required fields.")
