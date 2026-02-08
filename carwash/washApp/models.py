from django.db import models
from django.contrib.auth.models import User

class Vehicle(models.Model):
    VEHICLE_CHOICES = (
        ('Car', 'Car'),
        ('Bike', 'Bike'),
    )

    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_CHOICES)
    price = models.IntegerField()
    payment_success = models.BooleanField(default=False)
    date = models.DateField(auto_now_add=True)
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.vehicle_type
