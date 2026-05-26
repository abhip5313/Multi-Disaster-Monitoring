import boto3
import os
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.getenv("TABLE_NAME"))


def get_latest(city):

    res = table.query(
        KeyConditionExpression=Key("location_id").eq(city),
        ScanIndexForward=False,
        Limit=5
    )

    items = res.get("Items", [])

    if not items:
        return None

    for item in items:
        if item.get("type") == "prediction":
            return item

    return items[0]