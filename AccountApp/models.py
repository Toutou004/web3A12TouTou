from django.db import models   
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
# Create your models here.


class User(AbstractUser):
    pass

class Specialty(models.Model):
    name = models.CharField(max_length=100)
    doctors= models.ManyTOManyField('Doctor')
class Doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(max_length=8 , validators=[phone_validator])
    specialties= models.ManyTOManyField( 'Speciality', related_name'doctors')
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True)
    phone = models.CharField(max_length=8)
    birth_date = models.DateField()

from django.db import models

class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()
    appointment_date = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    status = models.CharField(
        max_length=9, choices=Status.choices,
        default=Status.PENDING
    )

    prescription = models.FileField(
        upload_to="prescriptions/", blank=True
    )

    doctor = models.ForeignKey(
        "AccountApp.Doctor", on_delete=models.CASCADE
    )
    patient = models.ForeignKey(
        "AccountApp.Patient", on_delete=models.CASCADE
    )

