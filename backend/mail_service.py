import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

SMTP_HOST = "localhost"
SMTP_PORT = 1025
FROM = "admin@placementportal.com"

def send_email(to, subject, html_body):
    """Utility to send basic HTML emails"""
    msg = MIMEText(html_body, "html")
    msg["Subject"] = subject
    msg["From"] = FROM
    msg["To"] = to

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.sendmail(FROM, [to], msg.as_string())

def send_email_with_attachment(to, subject, html_body, filename, file_content):
    """Utility to send emails with a file attachment"""
    msg = MIMEMultipart()
    msg["Subject"] = subject
    msg["From"] = FROM
    msg["To"] = to

    # Attach the HTML body
    msg.attach(MIMEText(html_body, "html"))

    # Attach the CSV File
    part = MIMEApplication(file_content, Name=filename)
    part['Content-Disposition'] = f'attachment; filename="{filename}"'
    msg.attach(part)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.sendmail(FROM, [to], msg.as_string())