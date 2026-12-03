from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AccountApp.models import User, Doctor, Patient, Specialty


@admin.register(User)
class UserAdminPerso(UserAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name',
        'email', 'is_staff', 'is_active',
    )
    list_editable = ('is_active',)
    list_filter = ('is_staff', 'is_active', 'is_superuser')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('username',)


@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name',
        'license_number', 'phone', 'is_active',
    )
    list_editable = ('is_active',)
    list_filter = ('specialties', 'is_active')
    search_fields = (
        'username', 'first_name', 'last_name',
        'license_number', 'phone', 'specialties__name',
    )
    ordering = ('username',)
    filter_horizontal = ('specialties',)


@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 'username', 'first_name', 'last_name',
        'national_id', 'phone', 'birth_date', 'is_active',
    )
    list_editable = ('is_active',)
    list_filter = ('birth_date', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'national_id', 'phone')
    ordering = ('username',)
    # décroissant : ('-username',)


@admin.register(Specialty)
class SpecialtyAdminPerso(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)
    