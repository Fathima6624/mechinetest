from django import forms
from management.models import Employee



from django.contrib.auth.models import User

class employeeForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields=['name','age','department','email','phone']


class RegistrationForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=User
        fields=['username','password','email']



