from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

class GuardProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    shift = models.CharField(max_length=50, choices=[
        ('Day', 'Day Shift'),
        ('Night', 'Night Shift'),
    ])

    def __str__(self):
        return self.full_name


from django.db import models
from users.models import User

class Guard(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, limit_choices_to={'role': 'staff'})
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    shift = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class Attendance(models.Model):
    guard = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'guard'})
    date = models.DateField(auto_now_add=True)
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[('Present', 'Present'), ('Absent', 'Absent')], default='Present')

    def __str__(self):
        return f"{self.guard.username} - {self.date}"

