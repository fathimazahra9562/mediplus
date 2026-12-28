from django.shortcuts import render, redirect
from django.contrib.auth.hashers import (
    make_password,
    check_password,
    identify_hasher
)
from .models import *


# Home page
def index(request):
    return render(request, 'index.html')


def home(request):
    return render(request, 'index.html')


# Services page
def services(request):
    return render(request, 'services.html')


# Contact page
def contact(request):
    return render(request, 'contact.html')


# User registration
def user_register(request):
    if request.method == "POST":
        userphoto = request.FILES.get("userphoto")
        username = request.POST.get("username")
        useremail = request.POST.get("useremail")
        userphone = request.POST.get("userphone")
        userpassword = request.POST.get("userpassword")

        data = user_details(
            userphoto=userphoto,
            username=username,
            useremail=useremail,
            userphone=userphone,
            userpassword=make_password(userpassword)
        )

        data.save()
        return redirect('home')

    return render(request, 'user_register.html')


# User login
def login(request):
    if request.method == "POST":
        useremail = request.POST.get("useremail")
        userpassword = request.POST.get("userpassword")

        try:
            data = user_details.objects.get(useremail=useremail)

            stored_password = data.userpassword

            try:
                identify_hasher(stored_password)
                password_valid = check_password(
                    userpassword,
                    stored_password
                )

            except ValueError:
                # Support old accounts with plain-text passwords.
                password_valid = stored_password == userpassword

                # Upgrade the old password to a secure hash.
                if password_valid:
                    data.userpassword = make_password(userpassword)
                    data.save(update_fields=["userpassword"])

            if password_valid:
                request.session['uid'] = data.id
                return redirect('home')

        except user_details.DoesNotExist:
            pass

        return render(request, 'login.html', {
            'error': 'Invalid email or password'
        })

    return render(request, 'login.html')


# Logout
def logout(request):
    request.session.flush()
    return redirect('home')
