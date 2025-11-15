import yagmail
from src.config import EMAIL_USER

def send_email_with_attachment(recipient,subject, body, attachment_path):
    yag = yagmail.SMTP(EMAIL_USER)
    yag.send(
        to=recipient,
        subject=subject,
        contents=body,
        attachments=attachment_path
    )

    print(f"Correo enviado a {recipient}")