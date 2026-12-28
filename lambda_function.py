import os
import smtplib
from email.message import EmailMessage
from urllib.parse import unquote_plus


def lambda_handler(event, context):

    sender = os.environ["SENDER_EMAIL"]
    receiver = os.environ["RECEIVER_EMAIL"]
    app_password = os.environ["GMAIL_APP_PASSWORD"]

    try:
        for record in event["Records"]:

            bucket = record["s3"]["bucket"]["name"]
            filename = unquote_plus(
                record["s3"]["object"]["key"]
            )

            msg = EmailMessage()
            msg["Subject"] = "CloudFile Alert - New Upload"
            msg["From"] = sender
            msg["To"] = receiver

            msg.set_content(
                f"Hello!\n\n"
                f"A new file was uploaded to your S3 bucket.\n\n"
                f"Bucket: {bucket}\n"
                f"File: {filename}\n\n"
                f"CloudFile Alert"
            )

            with smtplib.SMTP_SSL(
                "smtp.gmail.com", 465, timeout=20
            ) as smtp:

                smtp.login(sender, app_password)
                smtp.send_message(msg)

            print(f"Email sent for file: {filename}")

        return {
            "statusCode": 200,
            "body": "Gmail notification sent successfully!"
        }

    except Exception as error:
        print("Notification error:", repr(error))
        raise