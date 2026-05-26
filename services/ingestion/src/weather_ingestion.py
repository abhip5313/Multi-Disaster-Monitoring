import json
import os
import boto3
import requests
import time
from decimal import Decimal

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.getenv("TABLE_NAME"))

API_KEY = os.getenv("OPENWEATHER_API_KEY")

CITIES = ["Pune", "Mumbai", "Nashik"]


# ✅ SAFE DECIMAL CONVERTER (timestamp untouched)
def convert_to_decimal(data):
    if isinstance(data, float):
        return Decimal(str(data))
    elif isinstance(data, dict):
        new = {}
        for k, v in data.items():
            # 🔥 DO NOT TOUCH timestamp
            if k == "timestamp":
                new[k] = str(v)
            else:
                new[k] = convert_to_decimal(v)
        return new
    elif isinstance(data, list):
        return [convert_to_decimal(i) for i in data]
    else:
        return data


def fetch(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)

    if res.status_code != 200:
        raise Exception(f"API failed for {city}")

    return res.json()


def transform(data, city):
    return {
        "location_id": city,

        # ✅ ALWAYS STRING (matches DynamoDB schema)
        "timestamp": str(time.time()),

        "temperature": float(data["main"]["temp"]),
        "humidity": int(data["main"]["humidity"]),
        "pressure": int(data["main"]["pressure"]),

        "wind_speed": float(data["wind"]["speed"]),
        "cloud_cover": int(data["clouds"]["all"]),

        "rain": float(data.get("rain", {}).get("1h", 0))
    }


def lambda_handler(event, context):

    results = []

    for city in CITIES:
        try:
            raw = fetch(city)
            item = transform(raw, city)

            # ✅ FIX: convert safely
            item = convert_to_decimal(item)

            table.put_item(Item=item)

            results.append({
                "city": city,
                "status": "success"
            })

        except Exception as e:
            results.append({
                "city": city,
                "status": "failed",
                "error": str(e)
            })

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }