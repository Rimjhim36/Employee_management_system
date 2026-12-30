from django.shortcuts import render
# ham ne builltin authentication use kiya hai esiliy uska koi login manually  ahi likhenge 
# logout ka logic ke liye import kiy from rest_framework.decorators import api_view, permission_classes
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

# response bhejne ke liye import kiya 
from rest_framework.response import Response
from rest_framework import status

# register api ke liye
from .serializers import RegisterSerializer
from rest_framework.permissions import AllowAny
# Create your views here.

# logout krne ke liye business logic

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_user(request):
    # Delete current authentication token
    request.auth.delete()

    # Return successful logout response
    return Response(
        {"message": "Logout successful"},
        status=status.HTTP_200_OK
    )

# regiister api ke liye logic
@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )