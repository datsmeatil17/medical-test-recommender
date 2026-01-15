import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "diabetes_model.pkl")

model = joblib.load(MODEL_PATH)

def predict_diabetes_risk(user_input):
    df = pd.DataFrame([user_input])
    prob = model.predict_proba(df)[0][1]

    if prob < 0.3:
        return "Low", prob
    elif prob < 0.6:
        return "Medium", prob
    else:
        return "High", prob