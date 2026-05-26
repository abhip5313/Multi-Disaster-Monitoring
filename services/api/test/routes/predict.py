from src.storage.read import get_latest
from src.utils.geo import nearest_city
from src.utils.response import success, error


def predict(event):

    params = event.get("queryStringParameters") or {}

    city = params.get("city")

    try:
        if not city:

            lat = float(params.get("lat"))
            lng = float(params.get("lng"))

            city = nearest_city(lat, lng)

    except:
        return error("Invalid parameters", 400)

    data = get_latest(city)

    if not data:
        return error("No prediction found", 404)

    body = {
        "city": city,
        "storm_score": data.get("storm_score", 0),
        "severity": data.get("severity", "LOW"),
        "confidence": data.get("confidence", "LOW"),
        "reasons": data.get("reasons", []),
        "updated": data.get("timestamp", "")
    }

    return success(body)