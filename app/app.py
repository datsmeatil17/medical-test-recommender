'''import streamlit as st
from src.test_recommender import recommend

st.set_page_config(page_title="Medical Test Recommender", layout="centered")

st.title("🧬 Personalized Medical Test Recommendation")

age = st.slider("Age", 18, 65, 30)
gender = st.selectbox("Gender", ["Male", "Female"])
smoking = st.selectbox("Smoking", ["No", "Yes"])
alcohol = st.selectbox("Alcohol", ["No", "Yes"])
activity = st.selectbox("Activity Level", ["Low", "Medium", "High"])
bmi = st.number_input("BMI", 15.0, 40.0, 22.0)

symptoms = st.multiselect(
    "Select Symptoms",
    ["fatigue","thirst","frequent_urination","weight_gain","weight_loss",
     "hair_fall","chest_pain","shortness_of_breath","joint_pain","headache"]
)

if st.button("Recommend Tests"):
    user_data = {
        "age": age,
        "gender": 0 if gender == "Male" else 1,
        "smoking": 1 if smoking == "Yes" else 0,
        "alcohol": 1 if alcohol == "Yes" else 0,
        "activity_level": {"Low":0,"Medium":1,"High":2}[activity],
        "bmi": bmi,
        "symptoms": ",".join(symptoms)
    }

    results = recommend(user_data)

    st.subheader("🧪 Recommended Medical Tests")
    for test in results:
        st.success(test)