from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=63)
    description = models.TextField()
    publish_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

class Comments(models.Model):
    description = models.TextField()
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    related_to = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    publish_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.description