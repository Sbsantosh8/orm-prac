from rest_framework.serializers import ModelSerializer
from .models import Employee
from rest_framework import serializers


class EmployeeUserSerializer(ModelSerializer):
    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:

        model = Employee
        fields = ["id", "user", "department", "job_title", "salary", "department_name"]



    def validate(self,obj):
        
        print(obj,"obj")


    def create(self,validated_data):

        print(validated_data,"validated_data")

