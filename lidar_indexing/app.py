import subprocess
import json

def lambda_handler(event, context):

    try:
        result = subprocess.run(
            ["lasindex64"],
            capture_output=True,
            text=True
        )

        return {
            "statusCode": 200,
            "body": json.dumps({
                "returncode": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": str(e)
        }
