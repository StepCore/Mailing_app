from django.core.mail import send_mail

from mailing_app.models import Attempt


def send_mailing(mailing):
    recipients = mailing.recipients.all()
    message = mailing.message
    for recipient in recipients:
        try:
            send_mail(
                message.subject,
                message.body,
                'stpwn@yandex.ru',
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
            status = 'fail'
            error_message = str(e)

            Attempt.objects.create(
                mailing=mailing,
                status=status,
                server_response=error_message if status == 'fail' else 'OK'
            )
