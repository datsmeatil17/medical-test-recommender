from sklearn.feature_extraction.text import CountVectorizer

def encode_symptoms(df):
    """
    Converts symptom text into numerical features
    """
    vectorizer = CountVectorizer()
    symptom_matrix = vectorizer.fit_transform(df['symptoms'])
    return symptom_matrix, vectorizer