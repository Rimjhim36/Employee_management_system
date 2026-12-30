from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

# AbstractUser inherit karne se username, email, password, is_staff, is_active aur baaki authentication fields automatically mil jayengi.

class CustomUser(AbstractUser):
    pass