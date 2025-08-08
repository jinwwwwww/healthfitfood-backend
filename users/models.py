# users/models.py

from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    height = models.FloatField()
    weight = models.FloatField()
    gender = models.CharField(max_length=10)

    allergies = models.TextField(blank=True, null=True)
    conditions = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username
