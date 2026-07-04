from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin
from .managers import UserManager
# Create your models here.



class User(AbstractBaseUser,PermissionsMixin):
    email=models.EmailField(unique=True)

    is_active=models.BooleanField(default=True)
    is_varified=models.BooleanField(default=False)
    is_staff=models.BooleanField(default=False)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []


    def __str__(self):
        return self.email