from django.shortcuts import render
from .models import User

def register(request):
    if request.method == "POST":
        User.objects.create(
            User_name=request.POST['username'],
            Gender=request.POST['gender'],
            Contact_no=request.POST['contact'],
            Email=request.POST['email'],
            Password=request.POST['password'],
            IsAdmin=0
        )
    return render(request, 'register.html')
