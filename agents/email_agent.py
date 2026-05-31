import smtplib
import os

from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def email_agent(
    recipient_email,
    subject,
    content
):

    try:

        msg = MIMEMultipart()

        msg["From"] = EMAIL_ADDRESS
        msg["To"] = recipient_email
        msg["Subject"] = subject

        msg.attach(
            MIMEText(content, "plain")
        )

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD
        )

        server.send_message(msg)

        server.quit()

        return "Email sent successfully."

    except Exception as e:
        return f"Email Error: {str(e)}"


# ==========================
# TESTING
# ==========================

if __name__ == "__main__":

    result = email_agent(
        recipient_email=input(
            "Recipient Email: "
        ),
        subject="Test Email",
        content="Hello from Phase B."
    )

    print(result)