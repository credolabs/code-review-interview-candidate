from django.contrib.auth.models import User
from django.db import models


class ApiToken(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="api_token"
    )
    key = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return f"token for {self.user.username}"


class Todo(models.Model):
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="todos"
    )
    title = models.CharField(max_length=255)
    completed = models.BooleanField(default=False)
    position = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def as_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "position": self.position,
        }
