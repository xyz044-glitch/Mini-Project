import streamlit as st
import pandas as pd
import joblib

model = joblib.load("chocolate_premium_classification_model.pkl")

st.title("🍫 Chocolate Premium Quality Prediction System")
st.write("Enter chocolate details to predict whether the chocolate is Premium or Not Premium.")

cocoa_percent = st.number_input(
    "Enter Cocoa Percentage (%)",
    min_value=0.0,
    max_value=100.0,
    value=70.0
)

chocolate_age = st.number_input(
    "Enter Chocolate Age (Years)",
    min_value=0.0,
    value=5.0
)

is_local_bean = st.selectbox(
    "Is Local Bean?",
    ["Yes", "No"]
)

if st.button("Predict Chocolate Quality"):
    local_bean_value = 1 if is_local_bean == "Yes" else 0

    new_chocolate = pd.DataFrame([{
        "cocoa_percent": cocoa_percent,
        "Chocolate_Age": chocolate_age,
        "Is_Local_Bean": local_bean_value
    }])

    prediction = model.predict(new_chocolate)

    if prediction[0] == 1:
        st.success("🏆 PREMIUM")
    else:
        st.error("⚠️ NOT PREMIUM")
