from django.db import connection
from django.http import HttpResponse
from django.contrib.auth import authenticate
from .models import Post
from .models import Comment
from django.shortcuts import render 


def home(request):
    return HttpResponse("blog home")


# Vulnerability 1 — SQL Injection
def search(request):
    query = request.GET.get("q")

    cursor = connection.cursor()

    raw_query = f"SELECT * FROM blog_post WHERE title LIKE '%{query}%'"
    cursor.execute(raw_query)

    results = cursor.fetchall()

    return HttpResponse(results)

# usage
# http://127.0.0.1:8000/search/?q=Admin
# http://127.0.0.1:8000/search/?q=' OR 1=1--



# Vulnerability 3 — Broken Authentication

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


# def login_view(request):
#     username = request.POST.get("username")
#     password = request.POST.get("password")

#     user = authenticate(username=username, password=password)

#     if user:
#         return HttpResponse("Logged in")
#     else:
#         return HttpResponse("Invalid login")


# Vulnerability 4 — IDOR (Insecure Direct Object Reference (IDOR))
def view_post(request, id):
    post = Post.objects.get(id=id)
    return HttpResponse(post.content)

# XSS Vulnerability
def add_comment(request):
    text = request.GET.get("text")

    Comment.objects.create(
        post_id=1,
        text=text
    )

    return HttpResponse("Comment added")

# usage
# http://127.0.0.1:8000/comment/?text=hello
# http://127.0.0.1:8000/comment/?text=<script>alert('xss')</script>