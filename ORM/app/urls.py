from django.contrib import admin
from django.urls import path, include
from .views import EmployeeUserDetails

urlpatterns = [
    path("emp-users/", EmployeeUserDetails.as_view()),
]
