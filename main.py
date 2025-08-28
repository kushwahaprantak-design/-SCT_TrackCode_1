import streamlit as st
import time

# Conversion functions
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

# Streamlit UI
st.set_page_config(page_title="🌡️ Temperature Converter", page_icon="🔥", layout="centered")

st.title("🌡️ Temperature Converter")
st.write("Convert temperatures between **Celsius, Fahrenheit, and Kelvin** with a little animation!")

# User input
conversion_type = st.radio(
    "Choose conversion:",
    ("Celsius to Fahrenheit & Kelvin", 
     "Fahrenheit to Celsius & Kelvin", 
     "Kelvin to Celsius & Fahrenheit")
)

temp_value = st.number_input("Enter the temperature value:", step=0.1)

if st.button("Convert"):
    # Animation effect
    progress = st.progress(0)
    status = st.empty()
    for i in range(100):
        progress.progress(i + 1)
        status.text(f"Converting... {i+1}%")
        time.sleep(0.02)
    progress.empty()
    status.empty()
    
    # Show results
    if conversion_type == "Celsius to Fahrenheit & Kelvin":
        st.success(f"✅ {temp_value} °C = {celsius_to_fahrenheit(temp_value):.2f} °F")
        st.success(f"✅ {temp_value} °C = {celsius_to_kelvin(temp_value):.2f} K")

    elif conversion_type == "Fahrenheit to Celsius & Kelvin":
        st.success(f"✅ {temp_value} °F = {fahrenheit_to_celsius(temp_value):.2f} °C")
        st.success(f"✅ {temp_value} °F = {fahrenheit_to_kelvin(temp_value):.2f} K")

    elif conversion_type == "Kelvin to Celsius & Fahrenheit":
        st.success(f"✅ {temp_value} K = {kelvin_to_celsius(temp_value):.2f} °C")
        st.success(f"✅ {temp_value} K = {kelvin_to_fahrenheit(temp_value):.2f} °F")
