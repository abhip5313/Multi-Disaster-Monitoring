from src.storage.read import get_latest_weather, get_latest_imagery
from src.storage.write import save_prediction
from src.engine.score import calculate_score
from src.engine.severity import get_severity
from src.engine.confidence import get_confidence
from src.utils.logger import log

LOCATIONS = ["Pune", "Mumbai", "Nashik"]

def lambda_handler(event, context):

    for city in LOCATIONS:

        current, previous = get_latest_weather(city)
        imagery = get_latest_imagery()

        if not current:
            log(f"No weather data for {city}")
            continue

        score, reasons = calculate_score(current, previous, imagery)

        result = {
            "storm_score": score,
            "severity": get_severity(score),
            "confidence": get_confidence(score),
            "reasons": reasons
        }

        save_prediction(city, result)

        log(f"Saved prediction for {city}")

    return {
        "statusCode": 200,
        "body": "Prediction completed"
    }