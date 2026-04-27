from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import ExamForm

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def fill_form(request):
    if request.method == "POST":
        ExamForm.objects.create(
            full_name=request.POST['full_name'],
            course=request.POST['course'],
            year=request.POST['year'],
            address=request.POST['address'],
            phone=request.POST['phone']
        )
        return render(request, 'success.html')

    return render(request, 'form.html')