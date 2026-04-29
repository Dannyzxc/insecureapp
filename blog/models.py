from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    text = models.TextField()


# Vulnerability 5 fix — Insecure Direct Object Reference (IDOR)
# Use UUID instead of integer ID
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)