import boto3
import os
from datetime import datetime

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.getenv("TABLE_NAME"))

def save_prediction(location_id, result):
    item = {
        "location_id": location_id,
        "timestamp": datetime.utcnow().isoformat(),
        "type": "prediction",
        **result
    }

    table.put_item(Item=item)