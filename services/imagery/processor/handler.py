import os
import io
import boto3
from PIL import Image
from datetime import datetime
from decimal import Decimal

s3 = boto3.client("s3")
ddb = boto3.resource("dynamodb")

BUCKET = os.getenv("BUCKET_NAME")
TABLE = os.getenv("TABLE_NAME")


# -------------------------
# SAFE IMAGE LOADER
# -------------------------
def load_image(key):

    obj = s3.get_object(Bucket=BUCKET, Key=key)
    body = obj["Body"].read()

    img = Image.open(io.BytesIO(body)).convert("L")
    img = img.resize((64, 64))

    return list(img.getdata())


# -------------------------
# GET LAST 2 IMAGES
# -------------------------
def get_last_two_keys():

    res = s3.list_objects_v2(
        Bucket=BUCKET,
        Prefix="satellite/"
    )

    items = res.get("Contents", [])

    if len(items) < 2:
        return None, None

    keys = sorted([x["Key"] for x in items])

    return keys[-2], keys[-1]


# -------------------------
# ANALYSIS ENGINE
# -------------------------
def analyze(prev_pixels, curr_pixels):

    total_diff = 0

    for a, b in zip(prev_pixels, curr_pixels):
        total_diff += abs(a - b)

    movement_score = round(total_diff / len(curr_pixels), 2)

    avg = sum(curr_pixels) / len(curr_pixels)
    cloud_density = round(100 - (avg / 255 * 100), 2)

    storm_signal = "LOW"

    if movement_score > 18 or cloud_density > 65:
        storm_signal = "MEDIUM"

    if movement_score > 28 and cloud_density > 72:
        storm_signal = "HIGH"

    confidence = min(95, int((movement_score + cloud_density) / 2))

    return {
        "movement_score": movement_score,
        "cloud_density": cloud_density,
        "storm_signal": storm_signal,
        "confidence": confidence
    }


# -------------------------
# SAFE SAVE TO DYNAMODB
# -------------------------
def save_result(result):

    table = ddb.Table(TABLE)

    # convert float → Decimal (VERY IMPORTANT)
    safe_result = {
        k: Decimal(str(v)) if isinstance(v, (float, int)) and k != "storm_signal"
        else v
        for k, v in result.items()
    }

    table.put_item(
        Item={
            "pk": "LATEST",
            "ts": datetime.utcnow().isoformat(),
            **safe_result
        }
    )


# -------------------------
# MAIN LAMBDA
# -------------------------
def lambda_handler(event, context):

    prev_key, curr_key = get_last_two_keys()

    if not prev_key or not curr_key:
        return {
            "status": "waiting",
            "message": "Need 2 images"
        }

    prev_pixels = load_image(prev_key)
    curr_pixels = load_image(curr_key)

    result = analyze(prev_pixels, curr_pixels)

    save_result(result)

    return {
        "status": "success",
        "analysis": result
    }