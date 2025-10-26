from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeUserSerializer
from rest_framework import status
from django.db import connection
from pdb import set_trace


# Create your views here.


class EmployeeUserDetails(APIView):

    def get(self, request):
        #  here only one db hit    (sql inner join)
        set_trace()
        emp_user = Employee.objects.select_related("user", "department")

        for emp in emp_user:
            print(emp.user.first_name)

        # here it will fetch select * from then it will select id from tb where id  = id  per object

        # emp_user = Employee.objects.all()
        # for emp in emp_user:
        #     print(emp.user.first_name)

        emp_user_val = list(emp_user)
        # emp_user = Employee.objects.all()
        # print(emp_user.query,"<< emp_user_query")

        print("Queries executed:")
        for q in connection.queries:
            print(q["sql"])

        print("Total queries executed:", len(connection.queries))
        serializer = EmployeeUserSerializer(emp_user, many=True)

        return Response({f"success : {serializer.data} "}, status=status.HTTP_200_OK)

    def post(self,request):

        data = request.data
        set_trace()
        serializer = EmployeeUserSerializer(data=data)

        if serializer.is_valid():

            serializer.save()

            return Response({"message : success"},status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    