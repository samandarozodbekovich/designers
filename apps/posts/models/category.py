from django.db import models

from .shared import BaseTimeModel


class Category(BaseTimeModel):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name