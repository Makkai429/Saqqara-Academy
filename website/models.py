from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Publication(models.Model):
    writer=models.CharField()
    title=models.CharField()
    publisher=models.CharField()
    year=models.CharField()

    def __str__(self):
        return f"{self.writer}, {self.title}, {self.publisher}, {self.year}"
    

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} comment"
