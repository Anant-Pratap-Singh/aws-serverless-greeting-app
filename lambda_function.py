
import json

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    name = params.get("name") or "Anant"

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        },
        "body": json.dumps({
            "message": f"Hello {name}! Welcome to AWS Serverless Computing.",
            "status": "success"
        })
    }
