def get_confidence(score):

    if score >= 75:
        return "HIGH"

    elif score >= 45:
        return "MEDIUM"

    return "LOW"