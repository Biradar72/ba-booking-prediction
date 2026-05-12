import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("F:/projects/Sample/BAML/model.pkl", "rb"))
columns = pickle.load(open("F:/projects/Sample/BAML/columns.pkl", "rb"))

st.title("British Airways Booking Prediction")

st.write("Enter customer details to predict booking likelihood.")

# Example inputs
purchase_lead = st.number_input("Purchase Lead", 0, 500)
length_of_stay = st.number_input("Length of Stay", 0, 100)
flight_hour = st.slider("Flight Hour", 0, 23)

# Create input dataframe
input_data = pd.DataFrame([[purchase_lead, length_of_stay, flight_hour]],
                          columns=["purchase_lead", "length_of_stay", "flight_hour"])

# Match training columns
for col in columns:
    if col not in input_data.columns:
        input_data[col] = 0

input_data = input_data[columns]

# Predict
if st.button("Predict Booking"):

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Customer is likely to complete booking.")
    else:
        st.error("Customer is unlikely to complete booking.")