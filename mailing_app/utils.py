from django.core.mail import send_mail

from config.settings import DEFAULT_FROM_EMAIL
from mailing_app.models import Attempt


def send_mailing(mailing):
    recipients = mailing.recipients.all()
    message = mailing.message
    for recipient in recipients:
        try:
            send_mail(
                message.subject,
                message.body,
                DEFAULT_FROM_EMAIL,
                [recipient.email],
                fail_silently=False,
            )
            status = 'success'
            Attempt.objects.create(
                mailing=mailing,
                status=status,
                server_response=status,
            )
        except Exception as e:
            Attempt.objects.create(
                mailing=mailing,
                status="fail",
                server_response=str(e)
            )
