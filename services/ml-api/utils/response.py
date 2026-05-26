import json

def success(body):
    return {
        "statusCode": 200,
        "body": json.dumps(body)
    }

def error(message, code=400):
    return {
        "statusCode": code,
        "body": json.dumps({"error": message})
    }