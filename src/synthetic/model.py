import pandas as pd
import joblib
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.multioutput import MultiOutputClassifier
from sklearn.ensemble import RandomForestClassifier

from .data_preprocessing import load_and_clean
from .feature_engineering import encode_symptoms


df = load_and_clean("data/raw/medical_data.csv")

X_symptoms, vectorizer = encode_symptoms(df)

X_numeric = df[['age','gender','smoking','alcohol','activity_level','bmi']]
X = pd.concat([
    pd.DataFrame(X_symptoms.toarray()),
    X_numeric.reset_index(drop=True)
], axis=1)
X.columns = X.columns.astype(str)

y = df['recommended_tests'].apply(lambda x: x.split(','))

mlb = MultiLabelBinarizer()
y_encoded = mlb.fit_transform(y)

model = MultiOutputClassifier(
    RandomForestClassifier(n_estimators=150, random_state=42)
)
model.fit(X, y_encoded)

joblib.dump(model, "src/test_model.pkl")
joblib.dump(vectorizer, "src/vectorizer.pkl")
joblib.dump(mlb, "src/label_binarizer.pkl")

print("✅ Model trained and saved")