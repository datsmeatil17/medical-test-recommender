import os
import random
import pandas as pd

random.seed(42)

SYMPTOMS = [
    "fatigue", "thirst", "frequent_urination", "weight_gain",
    "weight_loss", "hair_fall", "chest_pain", "shortness_of_breath",
    "joint_pain", "headache"
]

TEST_RULES = {
    "fatigue": ["CBC", "Vitamin D"],
    "thirst": ["Fasting Glucose", "HbA1c"],
    "frequent_urination": ["Urine Routine", "HbA1c"],
    "weight_gain": ["TSH"],
    "weight_loss": ["TSH", "HbA1c"],
    "hair_fall": ["Iron Studies", "Vitamin B12"],
    "chest_pain": ["ECG", "Lipid Profile"],
    "shortness_of_breath": ["Chest X-Ray", "CBC"],
    "joint_pain": ["CRP", "ESR"],
    "headache": ["Blood Pressure", "MRI"]
}

def generate_record():
    age = random.randint(18, 65)
    gender = random.choice(["Male", "Female"])
    smoking = random.choice(["Yes", "No"])
    alcohol = random.choice(["Yes", "No"])
    activity = random.choice(["Low", "Medium", "High"])
    bmi = round(random.uniform(18, 35), 1)

    symptoms = random.sample(SYMPTOMS, random.randint(1, 3))
    tests = set()
    for s in symptoms:
        tests.update(TEST_RULES[s])

    return {
        "age": age,
        "gender": gender,
        "smoking": smoking,
        "alcohol": alcohol,
        "activity_level": activity,
        "bmi": bmi,
        "symptoms": ",".join(symptoms),
        "recommended_tests": ",".join(tests)
    }

os.makedirs("data/raw", exist_ok=True)

data = [generate_record() for _ in range(1000)]
df = pd.DataFrame(data)

df.to_csv("data/raw/medical_data.csv", index=False)

print("✅ medical_data.csv created successfully")