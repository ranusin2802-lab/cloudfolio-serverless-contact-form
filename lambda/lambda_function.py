
import json
import boto3
import uuid
import re
from datetime import datetime, timezone

# AWS service connections
ses = boto3.client("ses", region_name="ap-south-1")

dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")
table = dynamodb.Table("contact-messages")

# Replace with your verified SES email address when deploying.
EMAIL = "ranusin2802@example.com"


def lambda_handler(event, context):
    headers = {
        "Access-Control-Allow-Origin": "*",
        "Content-Type": "application/json"
    }

    try:
        # Read incoming request
        body = json.loads(event.get("body") or "{}")

        if not isinstance(body, dict):
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "message": "Invalid request. Please submit the form again."
                })
            }

        name = body.get("name", "")
        email = body.get("email", "")
        message = body.get("message", "")

        # Validate field types
        if not all(isinstance(value, str) for value in [name, email, message]):
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "message": "All fields must contain text."
                })
            }

        # Remove unnecessary spaces
        name = name.strip()
        email = email.strip()
        message = message.strip()

        # Check required fields
        if not name or not email or not message:
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "message": "Please fill in all fields."
                })
            }

        # Validate email format
        if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "message": "Please enter a valid email address."
                })
            }

        # Validate message length
        if len(message) > 1000:
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "message": "Message must not exceed 1000 characters."
                })
            }

        # Save contact submission in DynamoDB
        table.put_item(
            Item={
                "id": str(uuid.uuid4()),
                "name": name,
                "email": email,
                "message": message,
                "createdAt": datetime.now(timezone.utc).isoformat()
            }
        )

        # Send contact form details through SES
        ses.send_email(
            Source=EMAIL,
            Destination={"ToAddresses": [EMAIL]},
            Message={
                "Subject": {
                    "Data": f"Portfolio Contact Form - {name}"
                },
                "Body": {
                    "Text": {
                        "Data": (
                            f"Name: {name}\n"
                            f"Email: {email}\n"
                            f"Message: {message}"
                        )
                    }
                }
            }
        )

        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps({
                "message": "Your message has been sent successfully!"
            })
        }

    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "headers": headers,
            "body": json.dumps({
                "message": "Invalid request format."
            })
        }

    except Exception as e:
        print("Error:", str(e))

        return {
            "statusCode": 500,
            "headers": headers,
            "body": json.dumps({
                "message": "Unable to process your message right now. Please try again later."
            })
        }
