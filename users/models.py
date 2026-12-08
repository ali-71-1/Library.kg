from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    phono_number = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='users/')
    bio = models.TextField()
    GENDER = (
        ('М', 'М'),
        ('Ж', 'Ж'),
    )
    gender = models.CharField(max_length=100, choices=GENDER)

    def __str__(self):
        return self.username