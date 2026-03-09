from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Pilot (models.Model):
    RANK_CHOICES = [
        ("J", "Junior"),
        ("I", "Intermediate"),
        ("S", "Senior")

    ]

    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    hours_flight = models.DecimalField(max_digits=5, decimal_places=2)
    rank = models.CharField(max_length=1, choices=RANK_CHOICES)

    def __str__(self):
        return f"{self.name} {self.surname}"


class Balloon (models.Model):
    TYPE_CHOICES= [
        ("S", "Small"),
        ("M", "Medium"),
        ("L", "Large")
    ]

    type = models.CharField(max_length=100, choices=TYPE_CHOICES)
    manufacturer = models.CharField(max_length=100)
    max_passengers = models.IntegerField()

    def __str__(self):
        return f"{self.type}"


class Airline (models.Model):
    name = models.CharField(max_length=100)
    year_made = models.IntegerField(default=2024)
    outside_eur = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} {self.outside_eur}"

class AirplaneCompaniesPilots(models.Model):
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE)
    pilot = models.ForeignKey(Pilot, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.airline} {self.pilot}"


class Flight (models.Model):
    code = models.IntegerField()
    take_off_airport = models.CharField(max_length=100)
    landing_airport = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    picture = models.ImageField(upload_to=None, null=True, blank=True)
    date = models.DateField()
    balloon = models.ForeignKey(Balloon, on_delete=models.CASCADE)
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE)
    pilot = models.ForeignKey(Pilot, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.code} {self.take_off_airport} - {self.landing_airport}"

