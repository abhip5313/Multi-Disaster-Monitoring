def build_features(cur, prev):

    pressure = float(cur.get("pressure", 0))
    pressure_prev = float(prev.get("pressure", 0))

    wind = float(cur.get("wind_speed", 0))
    wind_prev = float(prev.get("wind_speed", 0))

    humidity = float(cur.get("humidity", 0))
    cloud = float(cur.get("cloud_cover", 0))
    rain = float(cur.get("rain", 0))
    temp = float(cur.get("temperature", 0))

    pressure_drop = pressure_prev - pressure
    wind_rise = wind - wind_prev

    heat_index = temp + (humidity * 0.05)
    moisture = humidity * cloud / 100

    storm_energy = (
        wind *
        humidity *
        max(0, 1015 - pressure)
    ) / 100

    return {
        "humidity": humidity,
        "pressure": pressure,
        "wind_speed": wind,
        "cloud_cover": cloud,
        "rain": rain,
        "temperature": temp,
        "pressure_drop": pressure_drop,
        "wind_rise": wind_rise,
        "storm_energy": storm_energy,
        "heat_index": heat_index,
        "moisture_index": moisture
    }