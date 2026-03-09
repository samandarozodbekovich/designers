from django.db import models
from django.conf import settings

from .shared import BaseTimeModel
from .post import Post


class Comment(BaseTimeModel):
    post = models.ForeignKey(Post, on_delete=models.SET_NULL, null=True, blank=True, related_name="comments")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                             related_name="comments")
    message = models.TextField()
    
    def __str__(self):
        return f"Comment by {self.user} on {self.post}"