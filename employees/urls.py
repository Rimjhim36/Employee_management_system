from django.urls import path
from .views import all_employees
from .views import employee_detail

urlpatterns = [
    path("", all_employees, name = "all_employees"),
    path('<int:employee_id>/', employee_detail, name='employee_detail'),
]