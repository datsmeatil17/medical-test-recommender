print("🚀 Starting diabetes model training...")

import os
import joblib
from sklearn.ensemble import RandomForestClassifier
from src.common.preprocessing import clean_diabetes_data

DATA_PATH = "data/real/diabetes.csv"
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "diabetes_model.pkl")

print("📄 Loading dataset from:", DATA_PATH)

df = clean_diabetes_data(DATA_PATH)

print("📊 Dataset shape:", df.shape)
print("📊 Columns:", list(df.columns))

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

print("🤖 Training model...")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, MODEL_PATH)

print("✅ Diabetes model trained successfully")
print("💾 Model saved at:", MODEL_PATH)