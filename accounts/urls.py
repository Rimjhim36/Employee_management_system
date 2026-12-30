from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path('login/', obtain_auth_token, name='login'),  # login route jo ki inbuild logi use krta hai
    path('logout/', views.logout_user, name='logout'), # logout route jo manually banaya hai 
    path('register/', views.register_user, name='register'), # register user ke liye 
]