import requests
import boto3
import os
from datetime import datetime

table = boto3.resource("dynamodb").Table(os.getenv("TABLE_NAME"))
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def lambda_handler(event, context):

    cities = ["Mumbai", "Pune", "Nashik"]

    results = []

    for city in cities:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()

        item = {
            "location_id": city,
            "timestamp": datetime.utcnow().isoformat(),
            "temperature": res["main"]["temp"],
            "humidity": res["main"]["humidity"],
            "pressure": res["main"]["pressure"],
            "wind_speed": res["wind"]["speed"],
            "wind_direction": res["wind"].get("deg", 0),
            "cloud_cover": res["clouds"]["all"],
            "rain": res.get("rain", {}).get("1h", 0)
        }

        table.put_item(Item=item)
        results.append(item)

    return {
        "statusCode": 200,
        "body": {
            "message": "Weather data stored successfully",
            "data": results
        }
    }