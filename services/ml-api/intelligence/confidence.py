def calibrate_probability(prob, features):

    humidity = features["humidity"]
    pressure = features["pressure"]
    wind = features["wind_speed"]
    energy = features["storm_energy"]

    boost = 0

    # 🔥 strong storm signals
    if humidity > 85:
        boost += 3

    if wind > 30:
        boost += 5

    if pressure < 1000:
        boost += 4

    if energy > 80:
        boost += 6

    # ❄️ weak conditions reduce
    if humidity < 50:
        boost -= 5

    if wind < 10:
        boost -= 4

    prob = prob + boost

    # clamp 0–100
    prob = max(0, min(100, prob))

    return prob