import streamlit as st
import pandas as pd
import joblib

# Load trained model
model_path = r"C:\projects\Brain_Metastasis_AI\Brain_Metastasis_AI\models\brain_metastasis_rf.pkl"
model = joblib.load(model_path)

st.title("Brain Metastasis Risk Prediction AI")

st.write("Upload methylation dataset to predict metastasis risk.")

uploaded_file = st.file_uploader("Upload CSV file")

if uploaded_file:
    data = pd.read_csv(uploaded_file)

    if "metastasis_risk" in data.columns:
        data = data.drop(columns=["metastasis_risk"])

    prediction = model.predict(data)

    st.write("Prediction Results:")
    st.write(prediction)
