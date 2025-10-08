from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User  # needed to create users

# Create your views here.
@login_required
def index(request):
    return render(request, "web_app/index.html", {})

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, "web_app/login.html", {"error": "Invalid username or password"})

    return render(request, "web_app/login.html")

def logout_view(request):
    logout(request)
    return redirect('signup')

def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        # check if passwords match
        if password != password2:
            return render(request, "web_app/signup.html", {"error": "Passwords do not match"})

        if User.objects.filter(username=username).exists():
            return render(request, 'web_app/signup.html', {"error": "Username already exists"})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')

    return render(request, "web_app/signup.html")