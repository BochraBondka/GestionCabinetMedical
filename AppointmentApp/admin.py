from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'appointment_date', 'duration_minutes', 'status')
    list_filter = ('status', 'appointment_date')
    list_editable = ('status',)
    search_fields = ('duration_minutes', 'doctor__username')
    list_per_page = 2
    ordering = ('appointment_date',)
    # décroissant : ('-appointment_date',)
