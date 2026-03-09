from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .forms import employeeForm,RegistrationForm
from django.contrib.auth import authenticate,login,logout

from management.models import Employee

# Create your views here.

def register(request):
    if request.method=="POST":
        forms=RegistrationForm(request.POST)

        if forms.is_valid():
            user=forms.save()
            login(request,user)
            return redirect('employee_list')
    else:
        forms=RegistrationForm()
    return render(request,"register.html",{'form':forms})



     

     


def user_login(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]

        user=authenticate(request,username=username,password=password)

        if user :
            login(request,user)
            return redirect('employee_list')
    return render(request,"login.html")
        



def logout(request):
    logout(request)
    return redirect("login")


def employee_list(request):
    employees=Employee.object.all()
    return render(request,'employee_list.html',{'employees':employees})



def add_employee(request):
    form=employeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request,"add.html",{"form":form})


def delete_employee(request,id):
    emp=Employee.objects.get(id=id)
    emp.delete()
    return redirect("employee_list")

