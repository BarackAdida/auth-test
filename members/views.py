from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def login_user(request):
    username = request.POST["username"]
    password = request.POST["password"]
    user = authenticate(request, username=username, password=password)
    
    if user is not None:
        login(request, user)
    else:
        messages.error(request, "Invalid username or password")

def logout_user(request):
    logout(request)
    