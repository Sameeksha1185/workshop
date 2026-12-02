"""Adds 12 sample workshops so you can test pagination.

Run:  python manage.py add_sample_data
(Create a user first, e.g. with: python manage.py createsuperuser)
"""
from datetime import timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from workshops.models import Workshop

TITLES = [
    'Introduction to Django', 'Git and GitHub Basics', 'Docker for Beginners',
    'Machine Learning Primer', 'REST APIs with Python', 'Writing Research Papers',
    'Data Visualisation with Python', 'SQL Deep Dive', 'Cloud Computing 101',
    'Cyber Security Basics', 'Testing Python Code', 'Linux Command Line',
]


class Command(BaseCommand):
    help = 'Add sample workshops'

    def handle(self, *args, **options):
        user = User.objects.first()
        if user is None:
            self.stdout.write('Create a user first: python manage.py createsuperuser')
            return
        for i, title in enumerate(TITLES):
            start = timezone.now() + timedelta(days=i - 1, hours=2)
            Workshop.objects.create(
                title=title,
                speaker_name='Dr. Speaker %d' % (i + 1),
                speaker_email='speaker%d@example.com' % (i + 1),
                session_date=start,
                end_date=start + timedelta(hours=2),
                venue='Seminar Hall %d' % (i % 3 + 1),
                seat_limit=30,
                seats_taken=30 if i == 3 else i,
                description='A hands-on session on ' + title + '.',
                created_by=user,
            )
        self.stdout.write('Added %d workshops.' % len(TITLES))
