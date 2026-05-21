import base64
import json
import os
import subprocess
from urllib.parse import urlparse

import boto3
import requests

s3 = boto3.client("s3")
BUCKET_NAME = os.environ["GEO_JOBS_BUCKET_NAME"]
TMP_DIR = "/tmp"

def object_exists(bucket, key):
    try:
        s3.head_object(Bucket=bucket, Key=key)
        return True
    except Exception:
        return False

def upload_file(bucket, key, file_path):
    s3.upload_file(file_path, bucket, key)


def download_file(url, output_path):
    response = requests.get(url, stream=True, timeout=300)
    response.raise_for_status()

    with open(output_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                f.write(chunk)

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        lidar_url = body.get("lidarUrl")

        if not lidar_url:
            return {
                "statusCode": 400,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "error": "lidarUrl is required"
                })
            }

       # Extract filename from IGN Lidar URL
        parsed_url = urlparse(lidar_url)
        input_filename = os.path.basename(parsed_url.path)
        input_filename = input_filename.replace(".copc.laz", ".laz")

        if not input_filename:
            return {
                "statusCode": 400,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "error": "Unable to determine filename from URL"
                })
            }

        base_name = os.path.splitext(input_filename)[0]
        input_path = os.path.join(TMP_DIR, input_filename)
        lax_filename = f"{base_name}.lax"
        lax_path = os.path.join(TMP_DIR, lax_filename)
        s3_key = f"lax/{lax_filename}"

        # Check if lax already exists in s3
        if object_exists(BUCKET_NAME, s3_key):
            print("LAX already exists, return existing file")
            s3.download_file(
                BUCKET_NAME,
                s3_key,
                lax_path
            )

            # Read binary content
            with open(lax_path, "rb") as f:
                lax_binary = f.read()

            # Cleanup local tmp file
            try:
                os.remove(lax_path)
            except Exception:
                pass

            return {
                "statusCode": 200,
                "headers": {
                    "Content-Type": "application/octet-stream",
                    "Content-Disposition": f'attachment; filename="{lax_filename}"'
                },
                "isBase64Encoded": True,
                "body": base64.b64encode(lax_binary).decode("utf-8")
            }

        # Download lidar
        download_file(lidar_url, input_path)

        # Generate .lax
        result = subprocess.run(
            [
                "lasindex64",
                "-i",
                input_path
            ],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            return {
                "statusCode": 500,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "error": "lasindex64 failed",
                    "stdout": result.stdout,
                    "stderr": result.stderr
                })
            }

        # ---------------------------------------------------------
        # Verify output
        # ---------------------------------------------------------
        if not os.path.exists(lax_path):
            return {
                "statusCode": 500,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "error": ".lax file was not generated"
                })
            }

        # ---------------------------------------------------------
        # Upload to S3 (optional cache/storage)
        # ---------------------------------------------------------
        upload_file(
            BUCKET_NAME,
            s3_key,
            lax_path
        )

        # Read binary lax and cleanup
        with open(lax_path, "rb") as f:
            lax_binary = f.read()

        try:
            os.remove(input_path)
            os.remove(lax_path)
        except Exception:
            pass

        # Return binary file
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/octet-stream",
                "Content-Disposition": f'attachment; filename="{lax_filename}"'
            },
            "isBase64Encoded": True,
            "body": base64.b64encode(lax_binary).decode("utf-8")
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": str(e)
            })
        }