import smtplib
from email.mime.text import MIMEText

EMAIL = "your_email@gmail.com"
PASSWORD = "your_app_password"
TO_EMAIL = "receiver@gmail.com"

def send_email_alert(message):
    try:
        msg = MIMEText(message)
        msg['Subject'] = "FIM Alert 🚨"
        msg['From'] = EMAIL
        msg['To'] = TO_EMAIL

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        server.quit()

        print("📧 Email sent!")

    except Exception as e:
        print("Email error:", e)