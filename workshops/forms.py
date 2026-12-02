from django import forms
from django.utils import timezone

from .models import Workshop


class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = ['title', 'speaker_name', 'speaker_email', 'session_date',
                  'end_date', 'venue', 'seat_limit', 'seats_taken', 'description']
        labels = {
            'session_date': 'Start date and time',
            'end_date': 'End date and time',
            'seat_limit': 'Seat limit',
            'seats_taken': 'Seats already booked',
        }
        widgets = {
            'session_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
            'seat_limit': forms.NumberInput(attrs={'min': 1}),
            'seats_taken': forms.NumberInput(attrs={'min': 0}),
            'description': forms.Textarea(attrs={'rows': 5}),
        }

    def clean_session_date(self):
        start = self.cleaned_data['session_date']
        # Only block past dates for NEW workshops, so old ones can still be edited
        if not self.instance.pk and start < timezone.now():
            raise forms.ValidationError('The session date cannot be in the past.')
        return start

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if len(title) < 5:
            raise forms.ValidationError('Title must be at least 5 characters long.')
        return title
