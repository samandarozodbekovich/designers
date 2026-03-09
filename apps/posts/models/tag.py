from django.db import models
from apps.posts.models.shared import BaseTimeModel


class Tag(BaseTimeModel):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name