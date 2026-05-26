def pressure_drop(current, previous):
    return current - previous

def wind_rise(current, previous):
    return current - previous

def calculate_trends(current_item, previous_item):
    return {
        "pressure_drop": pressure_drop(
            float(current_item["pressure"]),
            float(previous_item["pressure"])
        ),
        "wind_rise": wind_rise(
            float(current_item["wind_speed"]),
            float(previous_item["wind_speed"])
        )
    }