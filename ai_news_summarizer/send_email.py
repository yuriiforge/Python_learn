import os
import smtplib
import ssl
from email.message import EmailMessage


def send_email(subject, body):
    host = "smtp.gmail.com"
    port = 465

    username = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")
    # The summary goes to your own address unless EMAIL_RECEIVER is set
    receiver = os.getenv("EMAIL_RECEIVER") or username

    message = EmailMessage()
    message["From"] = username
    message["To"] = receiver
    message["Subject"] = subject
    message.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(host, port, context=context, timeout=30) as server:
        server.login(username, password)
        server.send_message(message)
