from datetime import timedelta

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Workshop(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=100)
    speaker_email = models.EmailField()
    session_date = models.DateTimeField()          # when it starts
    end_date = models.DateTimeField()              # when it ends
    venue = models.CharField(max_length=150)
    seat_limit = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    seats_taken = models.PositiveIntegerField(default=0)
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workshops')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['session_date']

    def __str__(self):
        return self.title

    def clean(self):
        """Model-level rules. Django runs this for forms and for the admin."""
        if self.session_date and self.end_date:
            if self.end_date <= self.session_date:
                raise ValidationError({'end_date': 'End time must be after the start time.'})
            if self.end_date - self.session_date > timedelta(hours=8):
                raise ValidationError({'end_date': 'A workshop can be at most 8 hours long.'})
        if self.seat_limit and self.seats_taken > self.seat_limit:
            raise ValidationError({'seats_taken': 'Seats taken cannot be more than the seat limit.'})

    @property
    def seats_left(self):
        return self.seat_limit - self.seats_taken

    @property
    def status(self):
        """Used for the coloured badge: Past, Full or Upcoming."""
        if self.end_date < timezone.now():
            return 'Past'
        if self.seats_left <= 0:
            return 'Full'
        return 'Upcoming'
