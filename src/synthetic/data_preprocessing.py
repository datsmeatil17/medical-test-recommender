import pandas as pd

def load_and_clean(path):
    """
    Loads the medical dataset and performs basic preprocessing
    """
    df = pd.read_csv(path)

    df['smoking'] = df['smoking'].map({'Yes': 1, 'No': 0})
    df['alcohol'] = df['alcohol'].map({'Yes': 1, 'No': 0})
    df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})
    df['activity_level'] = df['activity_level'].map({
        'Low': 0,
        'Medium': 1,
        'High': 2
    })

    return df