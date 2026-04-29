from django.http import HttpResponse
from django.contrib.auth import authenticate
from django.shortcuts import render 


# Vulnerability 3 — Broken Authentication

# def login_view(request):
#     username = request.POST.get("username")
#     password = request.POST.get("password")

#     user = authenticate(username=username, password=password)

#     if user:
#         return HttpResponse("Logged in")
#     else:
#         return HttpResponse("Invalid login")


# Vulnerability 3 fix — Broken Authentication

# # case 1:
# Use Django's built-in authentication system and ensure secure password handling
def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)

        if user:
            return HttpResponse("Logged in")
        else:
            return HttpResponse("Invalid login")

    return render(request, "login.html")


# case 2:
# Secure Authentication
from django.contrib.auth import authenticate, login

def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")

    return render(request, "login.html")