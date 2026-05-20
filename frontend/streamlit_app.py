import streamlit as st
import requests

st.title("Mobile Price Prediction")

company = st.text_input("Company Name")
weight = st.number_input("Mobile Weight")
ram = st.number_input("RAM")
front_camera = st.number_input("Front Camera")
back_camera = st.number_input("Back Camera")
processor = st.text_input("Processor")
battery = st.number_input("Battery Capacity")
screen = st.number_input("Screen Size")
year = st.number_input("Launched Year")

if st.button("Predict Price"):

    data = {
        "Company_Name": company,
        "Mobile_Weight": weight,
        "RAM": ram,
        "Front_Camera": front_camera,
        "Back_Camera": back_camera,
        "Processor": processor,
        "Battery_Capacity": battery,
        "Screen_Size": screen,
        "Launched_Year": year
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    result = response.json()

    st.success(
        f"Predicted Price: ₹{result['Mobile Price Prediction']}"
    )