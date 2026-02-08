from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum
from .forms import EmployeeRegisterForm, VehicleForm
from .models import Vehicle
from datetime import date

# Employee Register
def register(request):
    form = EmployeeRegisterForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('login')
    return render(request, 'register.html', {'form': form})


# Employee Login
def employee_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
    return render(request, 'login.html')


def employee_logout(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    vehicles = Vehicle.objects.filter(date=date.today())
    return render(request, 'dashboard.html', {'vehicles': vehicles})


@login_required
def add_vehicle(request):
    form = VehicleForm(request.POST or None)
    if form.is_valid():
        form.save(user=request.user)
        return redirect('dashboard')
    return render(request, 'add_vehicle.html', {'form': form})


# Admin Login (Only superuser)
def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user and user.is_superuser:
            login(request, user)
            return redirect('report')
    return render(request, 'admin_login.html')


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


@login_required
def report(request):
    vehicle_type = request.GET.get('vehicle_type')
    selected_date = request.GET.get('date')

    vehicles = Vehicle.objects.all()

    if vehicle_type:
        vehicles = vehicles.filter(vehicle_type=vehicle_type)
    if selected_date:
        vehicles = vehicles.filter(date=selected_date)

    total_vehicles = vehicles.count()
    total_earnings = vehicles.filter(payment_success=True).aggregate(Sum('price'))['price__sum'] or 0

    return render(request, 'report.html', {
        'vehicles': vehicles,
        'total_vehicles': total_vehicles,
        'total_earnings': total_earnings
    })
