import pandas as pd

def clean_diabetes_data(path):
    df = pd.read_csv(path)

    cols = ["Glucose", "BloodPressure", "BMI", "Insulin", "Age", "Outcome"]
    df = df[cols]

    for col in ["Glucose", "BloodPressure", "BMI", "Insulin"]:
        df[col] = df[col].replace(0, df[col].median())

    return df
