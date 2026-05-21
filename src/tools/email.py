import smtplib
from email.message import EmailMessage


def send(host: str, user: str, password: str, to: str, subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["From"] = user
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)
    with smtplib.SMTP_SSL(host, 465) as s:
        s.login(user, password)
        s.send_message(msg)
