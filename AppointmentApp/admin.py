from django.contrib import admin
from AppointmentApp.models import Appointment
@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
    'id', 'reason', 'status',
    'duration_minutes', 'appointment_date',
    'doctor', 'patient',
    )
    list_editable = ('status',)
    list_filter = ('status', 'appointment_date')
    search_fields = ('duration_minutes','doctor__username',)
    ordering = ('appointment_date',)
# décroissant : ('-appointment_date',)x
# Register your models here.
