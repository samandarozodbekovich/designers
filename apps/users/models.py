from django.db import models
from django.contrib.auth.models import AbstractUser

from apps.posts.models.shared import BaseTimeModel

class User(BaseTimeModel, AbstractUser):

    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.username