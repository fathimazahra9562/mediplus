from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from mediplus.models import user_details, doctor_details
from user_app.models import appointment_details


# View all users
def userview(request):
    data = user_details.objects.all()
    return render(request, 'userview.html', {'userdata': data})


# Delete user
def userdelete(request, id):
    data = user_details.objects.get(pk=id)
    data.delete()
    return redirect(userview)


# Update user page
def userupdate(request, id):
    data = user_details.objects.get(pk=id)
    return render(request, 'userupdate.html', {'result': data})


# Save updated user details
def userupdates(request, id):
    data = user_details.objects.get(pk=id)

    if request.method == "POST":
        data.username = request.POST.get("username")
        data.useremail = request.POST.get("useremail")
        data.userphone = request.POST.get("userphone")

        # Update password only when a new password is entered
        new_password = request.POST.get("userpassword", "").strip()

        if new_password:
            data.userpassword = make_password(new_password)

        if "userphoto" in request.FILES:
            data.userphoto = request.FILES["userphoto"]

        data.save()
        return redirect(userview)

    return render(request, 'userupdate.html', {'result': data})


# Register doctor
def doctor_register(request):
    if request.method == "POST":
        docphoto = request.FILES["docphoto"]
        docname = request.POST.get("docname")
        docspeciallization = request.POST.get("docspeciallization")
        docpayment = request.POST.get("docpayment")
        doctiming = request.POST.get("doctiming")

        data = doctor_details(
            docphoto=docphoto,
            docname=docname,
            docspeciallization=docspeciallization,
            docpayment=docpayment,
            doctiming=doctiming
        )
        data.save()

    return render(request, 'doctor_register.html')


# View all doctors
def doctor_view(request):
    data = doctor_details.objects.all()
    return render(request, 'doctor_view.html', {'doctordata': data})


# Delete doctor
def doctordelete(request, id):
    data = doctor_details.objects.get(pk=id)
    data.delete()
    return redirect(doctor_view)


# Update doctor page
def doctorupdate(request, id):
    data = doctor_details.objects.get(pk=id)
    return render(request, 'doctorupdate.html', {'result': data})


# Save updated doctor details
def doctorupdates(request, id):
    if request.method == "POST":
        docphoto = request.FILES.get("docphoto")
        docname = request.POST.get("docname")
        docspeciallization = request.POST.get("docspeciallization")
        docpayment = request.POST.get("docpayment")
        doctiming = request.POST.get("doctiming")

        data = doctor_details.objects.get(pk=id)
        data.docname = docname
        data.docspeciallization = docspeciallization
        data.docpayment = docpayment
        data.doctiming = doctiming

        if docphoto:
            data.docphoto = docphoto

        data.save()
        return redirect(doctor_view)

    return render(request, 'doctorupdate.html')


# View appointments
def adminapp_view(request):
    data = appointment_details.objects.all()
    return render(request, 'adminapp_view.html', {'result': data})

