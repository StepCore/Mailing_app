from django.core.management.base import BaseCommand
from mailing_app.models import Mailing
from mailing_app.utils import send_mailing


class Command(BaseCommand):
    help = 'Send scheduled mailings'

    def handle(self, *args, **options):
        mailings = Mailing.objects.filter(status='started')
        for mailing in mailings:
            send_mailing(mailing)
