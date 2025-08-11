from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return render(request,'pages/home.html',{})
def about(request):
    return render(request,'pages/about.html',{})
def services(request):
    return render(request,'pages/services.html',{})
def contact(request):
    return render(request,'pages/contact.html',{})
def cars(request):
    """Render the cars listing page."""
    return render(request, 'carhouse/cars.html', {})

def car_details(request):
    """Render the car details page."""
    return render(request, 'carhouse/car-details.html', {})

def login_view(request):
    return render(request, 'carhouse/login.html')
def signup_view(request):
    return render(request, 'carhouse/signup.html')

# Create your views here.
