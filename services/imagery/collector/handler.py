import os
import requests
import boto3
from datetime import datetime

s3 = boto3.client("s3")

BUCKET = os.getenv("BUCKET_NAME")


def build_url():
    today = datetime.utcnow().strftime("%Y-%m-%d")

    # India region satellite image (stable WMS endpoint)
    return (
        "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi"
        f"?SERVICE=WMS"
        f"&REQUEST=GetMap"
        f"&VERSION=1.3.0"
        f"&LAYERS=VIIRS_SNPP_CorrectedReflectance_TrueColor"
        f"&FORMAT=image/jpeg"
        f"&TIME={today}"
        f"&CRS=EPSG:4326"
        f"&WIDTH=1024"
        f"&HEIGHT=1024"
        f"&BBOX=5,65,38,98"
    )


def lambda_handler(event, context):

    try:
        image_url = build_url()

        r = requests.get(image_url, timeout=30)
        r.raise_for_status()

        now = datetime.utcnow()

        key = f"satellite/{now.strftime('%Y/%m/%d/%H%M%S')}.jpg"

        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=r.content,
            ContentType="image/jpeg"
        )

        return {
            "status": "success",
            "bucket": BUCKET,
            "key": key,
            "bytes": len(r.content),
            "url": image_url,
            "time": now.isoformat()
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }