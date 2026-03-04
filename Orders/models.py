from django.db import models
from django.contrib.auth.models import User

from Profile.models import Customuser
from CheckOut.models import CheckOut

# Create your models here.

class Order(models.Model):
    user = models.ForeignKey(Customuser, on_delete=models.SET_NULL, null=True)
    checkout = models.ForeignKey(CheckOut, on_delete=models.SET_NULL, null=True)
    status = models.CharField("Статус", default="Не виконано")
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Статус {self.checkout} - {self.status}"

