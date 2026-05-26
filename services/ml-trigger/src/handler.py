import json
import boto3
import os

lambda_client = boto3.client("lambda")

ML_FUNCTION_NAME = os.getenv("ML_FUNCTION_NAME")

CITIES = ["Pune", "Mumbai", "Nashik"]

def lambda_handler(event, context):

    results = []

    for city in CITIES:
        try:
            response = lambda_client.invoke(
                FunctionName=ML_FUNCTION_NAME,
                InvocationType="RequestResponse",
                Payload=json.dumps({
                    "queryStringParameters": {
                        "city": city
                    }
                })
            )

            body = json.loads(response["Payload"].read())
            results.append(body)

        except Exception as e:
            print("Error:", e)

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }