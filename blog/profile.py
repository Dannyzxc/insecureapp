from django.shortcuts import render 


# Vulnerability  — Insecure Direct Object Reference (IDOR)
def profile(request, user_id):
    user = User.objects.get(id=user_id)
    return render(request, "profile.html", {"user": user})

# usage - attacker can change the user_id in the URL to access other users' profiles
# /profile/2
# /profile/3
# /profile/4


### case 1 - user can access their own profile
# secure version of profile view - only logged in users can access their own profile
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    user = request.user
    return render(request, "profile.html", {"user": user})

from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404


# case 2 - only admin/staff can access any user's profile
@login_required
def profile(request, user_id):

    # Allow only admin/staff
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not allowed to view this.")

    user = get_object_or_404(User, id=user_id)

    return render(request, "profile.html", {"user": user})


# case 3 - user can access their own profile and admin/staff can access any user's profile
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404

@login_required
def profile(request, user_id):

    # Allow if same user OR admin
    if request.user.id != user_id and not request.user.is_staff:
        return HttpResponseForbidden("Unauthorized access")

    user = get_object_or_404(User, id=user_id)

    return render(request, "profile.html", {"user": user})


# Even Better (Avoid predictable IDs)
# Attackers guess IDs easily.
# Use UUID instead of integer ID.

# Model change:
# import uuid

# class CustomUser(AbstractUser):
#     uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)


def profile(request, uuid):
    user = get_object_or_404(User, uuid=uuid)