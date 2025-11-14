from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class IncidentReport(models.Model):
    guard = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'staff'})
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='incident_files/', blank=True, null=True)
    date_reported = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.guard.username}"
