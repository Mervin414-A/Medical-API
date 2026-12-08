from django.db import models
from django.contrib.auth.models import User


class MedicineOrder(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    medicine_name = models.CharField(max_length=100)

    quantity = models.PositiveIntegerField()

    dosage = models.CharField(max_length=50)

    delivery_address = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.medicine_name