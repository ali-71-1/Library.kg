from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from django.contrib.auth.models import User
from users.models import CustomUser
from users.forms import CustomRegisterForm, CustomAuthForm

def register_view(request):
    if request.method == "POST":
        user_form = CustomAuthForm(request.POST, request.FILES)
        if user_form.is_valid():
            user_form.save()
            return redirect('/login/')
    else:
        user_form = CustomAuthForm()
    return render(request, 'register.html', {'form': user_form})


def auth_login_view(request):
    if request.method == "POST":
        user_form = AuthenticationForm(data=request.POST)
        if user_form.is_valid():
            user = user_form.get_user()
            login(request, user)
            return redirect('/profile/')
    else:
        user_form = AuthenticationForm()
    return render(request, 'login.html', {'form': user_form})

def auth_logout_view(request):
    logout(request)
    return redirect('/login/')

def profile_view(request):
    if not request.user.is_authenticated:
        return('/login/')
    user = CustomUser.objects.get(id=request.user.id)
    return render(request, 'profile.html', {'user': user})


