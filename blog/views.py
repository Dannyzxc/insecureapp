from django.db import connection
from django.http import HttpResponse
from django.contrib.auth import authenticate
from .models import Post
from .models import Comment
from django.shortcuts import render 


def home(request):
    return HttpResponse("blog home")

 
# Vulnerability 1 — SQL Injection
# this is a vulnerable code, do not use it in production
# def search(request):
#     name = request.GET.get("name")
#     query = f"SELECT * FROM users WHERE username = '{name}'"
#     result = User.objects.raw(query)
#     return render(request, "search.html", {"result": result})


# If Raw SQL Is Required then Use parameterized query.
# def search(request):
#     name = request.GET.get("name")
#     with connection.cursor() as cursor:
#         cursor.execute("SELECT * FROM auth_user WHERE username=%s",[name])
#         users = cursor.fetchall()



### usage
# http://127.0.0.1:8000/search/?q=Admin
# http://127.0.0.1:8000/search/?q=' OR 1=1--

# best fix is to use ORM instead of raw SQL
def search(request):
    name = request.GET.get("name")
    users = User.objects.filter(username=name)
    return render(request, "search.html", {"users": users})




# Sanitize user input, using bleach
import bleach

def comment(request):
    text = request.POST.get("comment")
    clean_text = bleach.clean(text)
    Comment.objects.create(text=clean_text)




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

