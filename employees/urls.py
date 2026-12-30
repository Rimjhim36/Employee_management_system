from django.urls import path
from . import views


urlpatterns = [
    path("", views.all_employees, name = "all_employees"),  #all employees routing
    path('new/', views.create_employee, name='create_employee'), # to add new employee
    path('<int:employee_id>/', views.employee_detail, name='employee_detail'), # to get through id
    path('update/<int:employee_id>/', views.update_employee, name='update_employee'), # update with id
    path('delete/<int:employee_id>/', views.delete_employee, name='delete_employee'), # deletion api 
]   