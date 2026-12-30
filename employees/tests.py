from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from .models import Employee


class EmployeeAPITestCase(APITestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testadmin",
            password="Test@12345",
            is_staff=True
        )

        self.client.force_authenticate(user=self.user)

        self.employee_data = {
            "full_name": "Rahul Sharma",
            "email": "rahul@example.com",
            "phone_number": "9876543210",
            "department": "IT",
            "designation": "Python Developer",
            "date_of_joining": "2026-12-30",
            "salary": "45000.00"
        }

    # Test 1: Create employee
    def test_create_employee(self):
        response = self.client.post(
            "/api/v1/employees/new/",
            self.employee_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Employee.objects.count(), 1)

    # Test 2: Duplicate email validation
    def test_duplicate_email(self):
        first_response = self.client.post(
            "/api/v1/employees/new/",
            self.employee_data,
            format="json"
        )

        self.assertEqual(
            first_response.status_code,
            status.HTTP_201_CREATED
        )

        response = self.client.post(
            "/api/v1/employees/new/",
            self.employee_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn("email", response.data)
        self.assertEqual(Employee.objects.count(), 1)

    # Test 3: Unauthenticated access
    def test_unauthenticated_access(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(
            "/api/v1/employees/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )