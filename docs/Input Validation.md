# Input Validation

Never trust input.

Example:

Vulnerable
# age = int(request.GET.get("age"))
Secure

Use Django Forms.

# from django import forms
# class ProfileForm(forms.Form):
#    age = forms.IntegerField(min_value=1, max_value=120)



