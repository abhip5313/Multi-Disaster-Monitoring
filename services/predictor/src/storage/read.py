import boto3
import os

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.getenv("TABLE_NAME"))

imagery_table = dynamodb.Table("storm-ai-imagery-signals")


def get_latest_weather(location_id):

    res = table.query(
        KeyConditionExpression="location_id = :loc",
        ExpressionAttributeValues={
            ":loc": location_id
        },
        ScanIndexForward=False,
        Limit=2
    )

    items = res.get("Items", [])

    if len(items) == 0:
        return None, None

    if len(items) == 1:
        return items[0], None

    return items[0], items[1]


def get_latest_imagery():

    res = imagery_table.get_item(
        Key={"pk": "LATEST"}
    )

    return res.get("Item", {})