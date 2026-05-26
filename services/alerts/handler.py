from telegram import send_telegram

def lambda_handler(event, context):

    city = event.get("location_id", "Unknown")
    severity = event.get("severity", "LOW")
    score = event.get("storm_score", 0)
    wind = event.get("wind_speed", 0)

    if severity not in ["HIGH", "SEVERE"]:
        return {
            "status": "skipped"
        }

    msg = f"""
⚡ Storm Alert

City: {city}
Severity: {severity}
Score: {score}
Wind: {wind} km/h
"""

    send_telegram(msg)

    return {
        "status": "sent"
    }