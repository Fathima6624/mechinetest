from django.db import models

# Create your models here.

from django.contrib.auth.models import User



# Create your models here.

class Employee(models.Model):
    name=models.CharField(max_length=20)
    age=models.DecimalField(max_digits=3 ,decimal_places=0)
    department=models.CharField(max_length=20)
    email=models.EmailField()
    phone=models.DecimalField(max_digits=3,decimal_places=0)

    def __str__(self):
        return f"{self.name} - {self.phone}"