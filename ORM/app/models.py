from django.db import models
from django.contrib.auth.models import User


# OneToOne: Each Employee has one Profile
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()


# OneToMany (ForeignKey): One Department has many Employees
class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)


class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    job_title = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)


# ManyToMany: Employees can be in multiple Projects and vice versa
class Project(models.Model):
    name = models.CharField(max_length=100)
    deadline = models.DateField()
    members = models.ManyToManyField(Employee, related_name="projects")

    
