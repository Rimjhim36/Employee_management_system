# Employee Management System

## Project Overview

The Employee Management System is a REST API-based
backend application developed using Python, Django,
and Django REST Framework.

The application allows authorized administrators to
create, retrieve, update, delete, search, and filter
employee records securely.

## Features

- User Registration, Login and Logout
- Custom User Model
- Token-Based Authentication
- Admin-Based Access Control
- Employee CRUD Operations
- Search Employees by Name and Email
- Filter Employees by Department
- Filter Employees by Designation
- Pagination (10 Records Per Page)
- Duplicate Email Validation
- Required Field Validation
- Negative Salary Validation
- HTTP Status Codes and Error Handling

## Technology Stack

- Python 3.x
- Django
- Django REST Framework
- SQLite
- Postman
- Git and GitHub

## Project Structure

```text
Employee_management_system/
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── employees/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── employee_management/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rimjhim36/Employee_management_system
```

### 2. Navigate to the Project Directory

```bash
cd Employee_Management_System/Backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Environment Configuration

Configure the environment variables required by
the Django settings before running the project.

Sensitive information such as secret keys, passwords,
and authentication tokens must not be committed
to the GitHub repository.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

If model changes require new migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a Superuser

```bash
python manage.py createsuperuser
```

Enter the required username, email, and password.

### 9. Start the Development Server

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

Django Admin Panel:

http://127.0.0.1:8000/admin/

## Employee Model

| Field | Data Type |
|---|---|
| employee_id | Auto-generated Primary Key |
| full_name | CharField |
| email | EmailField (Unique) |
| phone_number | CharField |
| department | CharField |
| designation | CharField |
| date_of_joining | DateField |
| salary | DecimalField |
| created_at | DateTimeField |

## Authentication and Permissions

The application uses Django REST Framework's
Token Authentication.

Users can register and log in to obtain an
authentication token.

Employee management APIs are restricted to
authorized staff users using IsAdminUser.

Newly registered users must be granted staff
status through the Django Admin Panel before
accessing employee management APIs.

Include the following header in protected requests:

```text
Authorization: Token YOUR_TOKEN
```

## API Endpoints

Base URL:

http://127.0.0.1:8000

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/accounts/register/ | Register User |
| POST | /api/v1/accounts/login/ | Login User |
| POST | /api/v1/accounts/logout/ | Logout User |

### Employee APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/v1/employees/ | List Employees |
| POST | /api/v1/employees/new/ | Create Employee |
| GET | /api/v1/employees/{id}/ | Employee Details |
| PUT | /api/v1/employees/update/{id}/ | Full Update |
| PATCH | /api/v1/employees/update/{id}/ | Partial Update |
| DELETE | /api/v1/employees/delete/{id}/ | Delete Employee |

## Sample API Requests and Responses

The following examples demonstrate the API usage.
Employee IDs, timestamps, and tokens may vary.

### 1. Register User

Method: POST

URL:

http://127.0.0.1:8000/api/v1/accounts/register/

Request Body:

```json
{
    "username": "employee_admin",
    "email": "admin@example.com",
    "password": "YOUR_STRONG_PASSWORD"
}
```

Expected Status: 201 Created

Sample Response:

```json
{
    "username": "employee_admin",
    "email": "admin@example.com"
}
```

### 2. Login User

Method: POST

URL:

http://127.0.0.1:8000/api/v1/accounts/login/

Request Body:

```json
{
    "username": "employee_admin",
    "password": "YOUR_STRONG_PASSWORD"
}
```

Expected Status: 200 OK

Sample Response:

```json
{
    "token": "YOUR_GENERATED_TOKEN"
}
```

### 3. Create Employee

Method: POST

URL:

http://127.0.0.1:8000/api/v1/employees/new/

Authorization:

```text
Authorization: Token YOUR_TOKEN
```

Request Body:

```json
{
    "full_name": "Rahul Sharma",
    "email": "rahul.sharma@example.com",
    "phone_number": "9876543210",
    "department": "IT",
    "designation": "Python Developer",
    "date_of_joining": "2026-12-30",
    "salary": "45000.00"
}
```

Expected Status: 201 Created

Sample Response:

```json
{
    "employee_id": 1,
    "full_name": "Rahul Sharma",
    "email": "rahul.sharma@example.com",
    "phone_number": "9876543210",
    "department": "IT",
    "designation": "Python Developer",
    "date_of_joining": "2026-12-30",
    "salary": "45000.00",
    "created_at": "2026-12-30T10:00:00Z"
}
```

### 4. Get All Employees

Method: GET

URL:

http://127.0.0.1:8000/api/v1/employees/

Expected Status: 200 OK

Sample Response:

```json
{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "employee_id": 1,
            "full_name": "Rahul Sharma",
            "email": "rahul.sharma@example.com",
            "phone_number": "9876543210",
            "department": "IT",
            "designation": "Python Developer",
            "date_of_joining": "2026-12-30",
            "salary": "45000.00",
            "created_at": "2026-12-30T10:00:00Z"
        }
    ]
}
```

### 5. Get Employee by ID

Method: GET

URL:

http://127.0.0.1:8000/api/v1/employees/1/

Expected Status: 200 OK

Sample Response:

```json
{
    "employee_id": 1,
    "full_name": "Rahul Sharma",
    "email": "rahul.sharma@example.com",
    "phone_number": "9876543210",
    "department": "IT",
    "designation": "Python Developer",
    "date_of_joining": "2026-12-30",
    "salary": "45000.00",
    "created_at": "2026-12-30T10:00:00Z"
}
```

### 6. Full Employee Update

Method: PUT

URL:

http://127.0.0.1:8000/api/v1/employees/update/1/

Request Body:

```json
{
    "full_name": "Rahul Sharma",
    "email": "rahul.sharma@example.com",
    "phone_number": "9876543210",
    "department": "IT",
    "designation": "Senior Python Developer",
    "date_of_joining": "2026-12-30",
    "salary": "60000.00"
}
```

Expected Status: 200 OK

The API returns the complete updated employee record.

### 7. Partial Employee Update

Method: PATCH

URL:

http://127.0.0.1:8000/api/v1/employees/update/1/

Request Body:

```json
{
    "salary": "65000.00"
}
```

Expected Status: 200 OK

Sample Response:

```json
{
    "employee_id": 1,
    "full_name": "Rahul Sharma",
    "email": "rahul.sharma@example.com",
    "phone_number": "9876543210",
    "department": "IT",
    "designation": "Senior Python Developer",
    "date_of_joining": "2026-12-30",
    "salary": "65000.00",
    "created_at": "2026-12-30T10:00:00Z"
}
```

### 8. Delete Employee

Method: DELETE

URL:

http://127.0.0.1:8000/api/v1/employees/delete/1/

Expected Status: 200 OK

Sample Response:

```json
{
    "message": "Employee deleted successfully"
}
```

### 9. Logout User

Method: POST

URL:

http://127.0.0.1:8000/api/v1/accounts/logout/

Authorization:

```text
Authorization: Token YOUR_TOKEN
```

Expected Status: 200 OK

Sample Response:

```json
{
    "message": "Logout successful"
}
```

The authentication token is deleted after logout.

## Search Employees

Employees can be searched using their full name
or email address.

The search is partial and case-insensitive.

### Search by Name

Method: GET

http://127.0.0.1:8000/api/v1/employees/?search=Rahul

### Search by Email

Method: GET

http://127.0.0.1:8000/api/v1/employees/?search=rahul.sharma@example.com

### Partial Search

Method: GET

http://127.0.0.1:8000/api/v1/employees/?search=Rah

## Employee Filtering

### Filter by Department

Method: GET

http://127.0.0.1:8000/api/v1/employees/?department=IT

### Filter by Designation

Method: GET

http://127.0.0.1:8000/api/v1/employees/?designation=Python%20Developer

### Combined Search and Filtering

Method: GET

http://127.0.0.1:8000/api/v1/employees/?search=Rahul&department=IT

### Combined Department and Designation Filtering

Method: GET

http://127.0.0.1:8000/api/v1/employees/?department=IT&designation=Python%20Developer

Department and designation filters use
case-insensitive exact matching.

Search and filter APIs return paginated responses
containing count, next, previous, and results.

If no employee matches the search or filter,
the response will be:

```json
{
    "count": 0,
    "next": null,
    "previous": null,
    "results": []
}
```

Expected Status: 200 OK

## Pagination

The employee listing API uses page-number
pagination with a maximum of 10 records per page.

### First Page

http://127.0.0.1:8000/api/v1/employees/?page=1

### Second Page

http://127.0.0.1:8000/api/v1/employees/?page=2

### Filtering with Pagination

http://127.0.0.1:8000/api/v1/employees/?department=IT&page=1

Pagination Response Fields:

- count: Total number of matching employees.
- next: URL of the next page.
- previous: URL of the previous page.
- results: Employee records on the current page.

At least 11 employee records are required to
test the second page.

## Validation and Error Handling

The application implements the following
validation rules:

- Employee email addresses must be unique.
- Required fields cannot be omitted.
- Salary cannot be negative.
- Invalid employee IDs return a 404 response.
- Unauthenticated requests return a 401 response.
- Non-staff users cannot access employee APIs.

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 OK | Successful Request |
| 201 Created | Resource Created Successfully |
| 400 Bad Request | Invalid Input or Validation Error |
| 401 Unauthorized | Missing or Invalid Authentication |
| 403 Forbidden | Insufficient Permissions |
| 404 Not Found | Resource or Page Not Found |
| 405 Method Not Allowed | Unsupported HTTP Method |

## API Testing

The APIs have been manually tested using Postman.

The following manual test cases cover the main
functionalities and validation requirements.

| Test Case | Expected Status |
|---|---|
| User Registration | 201 Created |
| Valid User Login | 200 OK |
| Invalid Login Credentials | 400 Bad Request |
| Create Employee | 201 Created |
| Retrieve All Employees | 200 OK |
| Retrieve Employee by ID | 200 OK |
| Update Employee | 200 OK |
| Delete Employee | 200 OK |
| Duplicate Email | 400 Bad Request |
| Missing Required Fields | 400 Bad Request |
| Negative Salary | 400 Bad Request |
| Missing Authentication Token | 401 Unauthorized |
| Invalid Authentication Token | 401 Unauthorized |
| Non-Staff User Access | 403 Forbidden |
| Invalid Employee ID | 404 Not Found |
| Unsupported HTTP Method | 405 Method Not Allowed |
| Search by Name | 200 OK |
| Search by Email | 200 OK |
| Filter by Department | 200 OK |
| Filter by Designation | 200 OK |
| Combined Search and Filtering | 200 OK |
| User Logout | 200 OK |

Pagination is implemented with 10 records per page.
Multiple-page pagination testing is pending.

## Automated Testing

Automated API tests are implemented using Django REST
Framework's APITestCase.

| Test Case | Expected Status | Result |
|---|---|---|
| Employee Creation | 201 Created | Passed |
| Duplicate Email Validation | 400 Bad Request | Passed |
| Unauthenticated Access | 401 Unauthorized | Passed |

### Run Automated Tests

```bash
python manage.py test employees -v 2
```

Test Results:

- Total Tests: 3
- Passed: 3
- Failed: 0
- Execution Time: 2.039 seconds

## Postman Collection

The APIs can be tested using Postman.

After the collection is exported, import the
Employee_Management_System.postman_collection.json
file into Postman.

Steps:

1. Open Postman.
2. Click Import.
3. Select the Postman Collection JSON file.
4. Start the Django development server.
5. Register a user or create a superuser.
6. Ensure the user has staff permissions.
7. Login to obtain an authentication token.
8. Add the token to protected API requests.
9. Execute the employee management APIs.

Base URL:

http://127.0.0.1:8000

## Security

- Token-based authentication.
- Staff-based access control.
- Password hashing using Django authentication.
- Serializer-based input validation.
- Authentication token invalidation on logout.

Sensitive configuration, database files,
virtual environments, and authentication tokens
should not be committed to GitHub.

## Author

Developed as part of the Django Backend Developer
Technical Assignment.

## Conclusion

The Employee Management System demonstrates
REST API development, authentication, database
management, CRUD operations, search, filtering,
pagination, and input validation using Django
and Django REST Framework.
