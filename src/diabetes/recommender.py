def recommend_tests(risk_level, user_input):
    """
    Recommend follow-up medical tests based on diabetes risk
    and basic clinical screening rules.
    """

    tests = []

    # Always recommended for screening
    tests.append("HbA1c")
    tests.append("Fasting Glucose")

    # If risk is medium or high, add complication screening
    if risk_level in ["Medium", "High"]:
        tests.append("Lipid Profile")
        tests.append("Kidney Function Test")

    # Age-based cardiovascular screening
    if user_input.get("Age", 0) >= 40:
        tests.append("ECG")

    return list(set(tests))