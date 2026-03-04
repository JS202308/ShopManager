from django.db import models

from Profile.models import Address, Customuser
from Cart.models import Cart

# Create your models here.


class CheckOut(models.Model):
    user = models.ForeignKey(Customuser, on_delete=models.SET_NULL, null=True, verbose_name="Користувач")  
    address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True)
    cart = models.ForeignKey(Cart, on_delete=models.SET_NULL, null=True)
    payment = models.BooleanField(default=False)

    def __str__(self):
        return f"Замовлення {self.id} від {self.user} до {self.address}"