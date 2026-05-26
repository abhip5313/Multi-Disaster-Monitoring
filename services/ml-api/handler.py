from predict import run_prediction

def lambda_handler(event, context):
    return run_prediction(event)