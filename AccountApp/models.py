
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator


# ==============================
# USER MODEL
# ==============================

class User(AbstractUser):
    pass


# ==============================
# DOCTOR MODEL
# ==============================

class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        'Specialty',
        related_name='doctors'
    )

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'


# ==============================
# PATIENT MODEL
# ==============================

class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[MinLengthValidator(8)]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    birth_date = models.DateField()

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'


# ==============================
# SPECIALTY MODEL
# ==============================

class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ==============================
# APPOINTMENT MODEL
# ==============================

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
        max_length=9,
        choices=Status.choices,
        default=Status.PENDING
    )

    prescription = models.FileField(
        upload_to="prescriptions/",
        blank=True
    )

    doctor = models.ForeignKey(
        "AccountApp.Doctor",
        on_delete=models.CASCADE,
        related_name="appointments"
    )

    patient = models.ForeignKey(
        "AccountApp.Patient",
        on_delete=models.CASCADE,
        related_name="appointments"
    )

    def __str__(self):
        return f"{self.patient} - {self.doctor} - {self.appointment_date}"
