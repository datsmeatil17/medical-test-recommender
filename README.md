#  Medical Test Recommendation System

##  Problem
People often undergo unnecessary medical tests or miss important ones due to lack of awareness.

##  Solution
This project recommends medical tests based on:
- Age & gender
- Lifestyle habits
- BMI
- Symptoms

## Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- Streamlit
- Git

##  How It Works
1. Synthetic medical data generation
2. Feature engineering (symptoms + numeric data)
3. Multi-label ML model
4. Real-time test recommendations via web app

##  Run Locally
```bash
pip install -r requirements.txt
python data/raw/generate_data.py
python -m src.model
streamlit run app/app.py