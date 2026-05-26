def generate_explanations(features):

    reasons = []

    if features["wind_speed"] > 30:
        reasons.append("High wind speed detected")

    if features["pressure"] < 1000:
        reasons.append("Low pressure system forming")

    if features["humidity"] > 85:
        reasons.append("High humidity supports storm")

    if features["storm_energy"] > 80:
        reasons.append("High storm energy observed")

    if features["pressure_drop"] > 3:
        reasons.append("Rapid pressure drop")

    if features["wind_rise"] > 5:
        reasons.append("Sudden wind increase")

    if len(reasons) == 0:
        reasons.append("No strong storm indicators")

    return reasons