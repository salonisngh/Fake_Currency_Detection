
import boto3
import uuid
from pathlib import Path
from botocore.exceptions import ClientError

BUCKET_NAME = "fake-currency-secure"
REGION = "ap-southeast-2"

s3 = boto3.client("s3", region_name=REGION)


def upload_image_to_s3(file):
    object_key = f"currency-images/{uuid.uuid4().hex}_{file.name}"

    try:
        s3.upload_fileobj(
            file,
            BUCKET_NAME,
            object_key,
            ExtraArgs={"ServerSideEncryption": "AES256"}
        )

        return {
            "bucket": BUCKET_NAME,
            "key": object_key,
            "message": "Image uploaded successfully"
        }

    except ClientError as error:
        print("S3 upload error:", error)
        raise
