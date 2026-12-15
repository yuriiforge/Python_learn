import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

SENDER = os.getenv("EMAIL_ADDRESS", "")
PASSWORD = os.getenv("EMAIL_APP_PASSWORD", "")
# Alerts go to your own address unless EMAIL_RECEIVER is set
RECEIVER = os.getenv("EMAIL_RECEIVER", "") or SENDER


def send_email(image_path):
    if not SENDER or not PASSWORD:
        print("Email skipped: fill in EMAIL_ADDRESS and EMAIL_APP_PASSWORD in .env")
        return

    print("send_email function started")
    email_message = EmailMessage()
    email_message["From"] = SENDER
    email_message["To"] = RECEIVER
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey, we just saw a new customer!")

    with open(image_path, "rb") as file:
        content = file.read()
    email_message.add_attachment(content, maintype="image", subtype="png",
                                 filename=os.path.basename(image_path))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as gmail:
            gmail.starttls()
            gmail.login(SENDER, PASSWORD)
            gmail.send_message(email_message)
    except (smtplib.SMTPException, OSError) as error:
        print(f"Email could not be sent: {error}")
        return
    print("send_email function ended")


if __name__ == "__main__":
    send_email(image_path="images/1.png")
