from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Vehicle

class EmployeeRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['vehicle_type', 'payment_success']

    def save(self, commit=True, user=None):
        vehicle = super().save(commit=False)
        if vehicle.vehicle_type == 'Car':
            vehicle.price = 400
        else:
            vehicle.price = 200

        if user:
            vehicle.added_by = user

        if commit:
            vehicle.save()
        return vehicle
