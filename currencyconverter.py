import streamlit as st

st.title("Currency Converter")

amount = st.number_input("Amount in USD")
rate = 83.2  # static example rate

if st.button("Convert to INR"):
    st.success(f"₹ {amount * rate}")
