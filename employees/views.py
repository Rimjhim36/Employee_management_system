
# from django.shortcuts import render
# from django.http import JsonResponse


# Create your views here.

#all employee data list get kiya 
# def all_employees(request):
#     employees = Employee.objects.all().values()
#     # print("yaha se query set start ho rahi hai")
#     # print(employees)
#     # print("yaha p query set khatam ho raha hai")
#     employees_list = list(employees)
#     # print(employees_list)
#     return JsonResponse({
#         "success":True,
#         "message": "All employees fetched successfully",
#         "count":len(employees_list),
#         "data":employees_list
#     },safe=False, status=200)

from .models import Employee
from .serializers import EmployeeSerializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

from django.shortcuts import get_object_or_404


# employees ke sare data get kiya
@api_view(["GET", "POST"])
def all_employees(request):
    if request.method == "GET":
        # Get all data from the employee table
        employees =  Employee.objects.all()
        serializer = EmployeeSerializers(employees, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    # used same api for creating new data in database 
    elif request.method == "POST":
        serializer = EmployeeSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# employees ke data ko id ke through get kr liya
@api_view(["GET"])
def employee_detail(request, employee_id):
    employee = get_object_or_404(Employee, employee_id=employee_id)
    serializer = EmployeeSerializers(employee)
    return Response(serializer.data, status=status.HTTP_200_OK)
