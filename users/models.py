from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager

# Create your models here.



class CustomUser(AbstractUser) :
    Role_choices = (
        
         ('viewer', 'Viewer'),
        ('editor', 'Editor'),
    )

    role = models.CharField(max_length=50, choices=Role_choices,default='viewer')

    is_verified = models.BooleanField(default=False)


    objects = UserManager()
    def __str__(self):
        return self.username