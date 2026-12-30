from django.urls import path
from . import views


urlpatterns = [
    path("", views.all_employees, name = "all_employees"),  #all employees ka routing
    path('new/', views.create_employee, name='create_employee'), # new employees ko add krne ke liye
    path('<int:employee_id>/', views.employee_detail, name='employee_detail'), # id ke through get krne ke liye
    path('update/<int:employee_id>/', views.update_employee, name='update_employee'), # id ke through update krne ka route
    path('delete/<int:employee_id>/', views.delete_employee, name='delete_employee'), # delete krne ka api 
]   