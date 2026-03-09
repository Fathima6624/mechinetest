from django.urls import path

from .views import register,user_login,logout,employee_list,add_employee,delete_employee

urlpatterns = [
    path("register",register,name="register"),
    path("login",user_login,name="login"),
    path("logout",logout,name='logout'),
    path('',employee_list,name="employee_list"),
    path('add',add_employee,name="add"),
    path('delete/<int:id>',delete_employee,name="delete")


]