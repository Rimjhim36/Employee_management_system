from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "status":200,
        "success": True,
        "message": "Welcome to Employee Management System",
        "endpoints": {
            "admin": "/admin/",
            "employees": "/api/v1/employees/",
            "accounts":"api/v1/accounts"
        }
    }, status=200)

