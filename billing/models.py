from django.db import models
from clients.models import ClientProfile

class Invoice(models.Model):
    client = models.ForeignKey(ClientProfile, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_issued = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Paid', 'Paid'),
            ('Overdue', 'Overdue')
        ],
        default='Pending'
    )

    def __str__(self):
        return f"Invoice #{self.id} - {self.client.name}"
