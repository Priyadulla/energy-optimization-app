# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class EnergyData(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    units_consumed = models.FloatField()

    def __str__(self):
        return f"{self.user.username} - {self.date}"