
import smtplib
import ssl
from email.message import EmailMessage
from getpass import getpass

SENDER = "sabarishsahanana23@gmail.com"
RECEIVER = "sabarishsahanana@gmail.com"

def send_email():
    password = "".join(
        getpass("Enter NEW App Password:dacywziaefxalrow ").split()
    )

    msg = EmailMessage()
    msg["Subject"] = "CloudFile Alert - Test"
    msg["From"] = SENDER
    msg["To"] = RECEIVER
    msg.set_content(
        "CloudFile Alert Gmail notification test successful!"
    )

    try:
        print("Connecting to Gmail...")

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            timeout=30,
            context=context
        ) as smtp:

            print("SMTP connected!")

            print("Logging in...")
            smtp.login(SENDER, password)

            print("Login successful!")
            smtp.send_message(msg)

            print("EMAIL SENT SUCCESSFULLY!")

    except Exception as error:
        print("FAILED:", repr(error))


if __name__ == "__main__":
    send_email()
