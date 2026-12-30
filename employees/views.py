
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
# databse me search or not found ke liye get kiya hai 
from django.shortcuts import get_object_or_404
# authentication ke liye import kiya hai
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAdminUser

# search filter ke liye import kiya 
from django.db.models import Q
# pagination ke liye import kiya 
from rest_framework.pagination import PageNumberPagination

# employees ke sare data get kiya
@api_view(["GET"])
@permission_classes([IsAdminUser])
def all_employees(request):
    employees = Employee.objects.all().order_by("employee_id")

    # Search by name or email ke liye use kiya hai 
    search = request.query_params.get("search")

    if search:
        employees = employees.filter(
            Q(full_name__icontains=search) |
            Q(email__icontains=search)
        )

    # Filter by department ke liye use kiya hai 
    department = request.query_params.get("department")

    if department:
        employees = employees.filter(
            department__iexact=department
        )

    # Filter by designation ke liye use kiya 
    designation = request.query_params.get("designation")

    if designation:
        employees = employees.filter(
            designation__iexact=designation
        )

    # Pagination krne ke liye
    paginator = PageNumberPagination()
    paginator.page_size = 10

    paginated_employees = paginator.paginate_queryset(
        employees, request
    )

    serializer = EmployeeSerializers(
        paginated_employees, many=True
    )

    return paginator.get_paginated_response(serializer.data)


# logic for creating new employee
@api_view(["POST"])
@permission_classes([IsAdminUser])
def create_employee(request):
    # Existing POST wala code yahan rakho 
    # elif request.method == "POST":
        serializer = EmployeeSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


# employees ke data ko id ke through get kr liya
@api_view(["GET"])
@permission_classes([IsAdminUser])
def employee_detail(request, employee_id):
    employee = get_object_or_404(Employee, employee_id=employee_id)
    serializer = EmployeeSerializers(employee)
    return Response(serializer.data, status=status.HTTP_200_OK)


# mployees ko edit kiya id ke through
@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def update_employee(request, employee_id):
    employee = get_object_or_404(
        Employee, employee_id=employee_id
    )

    serializer = EmployeeSerializers(
        employee,
        data=request.data,
        partial=(request.method == "PATCH")
    )

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

# employes ko delete krne ka api 
@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def delete_employee(request, employee_id):
    employee = get_object_or_404(
        Employee, employee_id=employee_id
    )

    employee.delete()

    return Response(
        {"message": "Employee deleted successfully"},
        status=status.HTTP_200_OK
    )