import json
import boto3

ses = boto3.client("ses", region_name="ap-south-1")

# Replace this placeholder with your verified email when deploying.
EMAIL = "YOUR_EMAIL@example.com"


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))

        name = body.get("name", "").strip()
        email = body.get("email", "").strip()
        message = body.get("message", "").strip()

        if not name or not email or not message:
            return {
                "statusCode": 400,
                "headers": {"Access-Control-Allow-Origin": "*"},
                "body": json.dumps({
                    "message": "Please fill in all fields."
                })
            }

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
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Your message has been sent successfully!"
            })
        }

    except Exception as e:
        print("Error:", str(e))
        return {
            "statusCode": 500,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "message": "Unable to send your message. Please try again."
            })
        }
