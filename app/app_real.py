import sys
import os

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)
import streamlit as st
from src.diabetes.model import predict_diabetes_risk
from src.diabetes.recommender import recommend_tests

st.title("🧬 Health Risk Screening – Phase 1 (Diabetes)")

glucose = st.number_input("Fasting Glucose", 50, 300, 100)
bp = st.number_input("Blood Pressure", 50, 200, 80)
bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
insulin = st.number_input("Insulin", 0.0, 300.0, 80.0)
age = st.slider("Age", 18, 80, 35)

if st.button("Assess Risk"):
    user = {
        "Glucose": glucose,
        "BloodPressure": bp,
        "BMI": bmi,
        "Insulin": insulin,
        "Age": age
    }

    risk, prob = predict_diabetes_risk(user)
    tests = recommend_tests(risk, user)

    st.subheader(f"Diabetes Risk: {risk}")
    st.write(f"Probability: {prob:.2f}")

    st.subheader("Recommended Follow-up Tests")
    for t in tests:
        st.success(t)

st.caption("⚠ Informational only. Not a medical diagnosis.")