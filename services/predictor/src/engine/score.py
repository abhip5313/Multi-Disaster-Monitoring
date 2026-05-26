def calculate_score(current, previous, imagery):

    score = 0
    reasons = []

    pressure = float(current.get("pressure", 1010))
    humidity = float(current.get("humidity", 50))
    wind = float(current.get("wind_speed", 0))
    rain = float(current.get("rain", 0))
    cloud = float(current.get("cloud_cover", 0))

    if previous:
        prev_pressure = float(previous.get("pressure", pressure))
        drop = prev_pressure - pressure

        if drop >= 4:
            score += 20
            reasons.append("Pressure dropped")

    if humidity >= 80:
        score += 15
        reasons.append("High humidity")

    if wind >= 25:
        score += 20
        reasons.append("Strong wind")

    if cloud >= 85:
        score += 10
        reasons.append("Dense cloud cover")

    if rain > 0:
        score += 10
        reasons.append("Rain started")

    # Satellite intelligence
    if imagery:

        density = float(imagery.get("cloud_density", 0))
        movement = float(imagery.get("movement_score", 0))

        if density > 70:
            score += 15
            reasons.append("Satellite heavy clouds")

        if movement > 20:
            score += 10
            reasons.append("Rapid cloud movement")

    if score > 100:
        score = 100

    return score, reasons