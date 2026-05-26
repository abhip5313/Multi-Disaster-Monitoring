from src.routes.predict import predict

def lambda_handler(event, context):

    path = event.get("rawPath", "/storm")

    if path in ["/storm", "/predict"]:
        return predict(event)

    return {
        "statusCode": 404,
        "body": "Route not found"
    }