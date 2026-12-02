from django.contrib import admin

from .models import Workshop


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'speaker_name', 'session_date', 'venue', 'seat_limit', 'seats_taken')
    list_filter = ('session_date', 'venue')
    search_fields = ('title', 'speaker_name', 'venue')
