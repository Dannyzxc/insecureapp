# Role Based Access Control (RBAC)

Create roles:
    Admin
    User
    Moderator


Using Django Groups

# python manage.py shell
# from django.contrib.auth.models import Group

# Group.objects.create(name="Admin")
# Group.objects.create(name="Moderator")
# Group.objects.create(name="User")

Assign Role

# user.groups.add(Group.objects.get(name="Admin"))

Check Role -
check role first before access, if user has no access to this then redirect them 
# def admin_dashboard(request):
#    if not request.user.groups.filter(name="Admin").exists():
#        return HttpResponseForbidden()
#    return render(request, "admin.html")

