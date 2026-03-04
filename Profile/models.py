from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.



class Customuser(AbstractUser):
    bio = models.TextField(max_length=500, blank=True, verbose_name="Коротка біографія")
    phone_number = models.CharField("Номер телефону", max_length=20)
    avatar = models.ImageField("Аватар", upload_to="avatars/", null=True, blank=True)
    is_staff = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Користувач"
        verbose_name_plural = "Користувачі"

    def __str__(self):
        return self.username or self.email or "Unnamed user"

class Address(models.Model):
    user = models.ForeignKey(Customuser, on_delete=models.CASCADE, verbose_name="Користувач")
    city = models.CharField("Місто", max_length=50)
    street = models.CharField("Вулиця", max_length=100)
    number = models.PositiveIntegerField("Номер будинку")
    create_at = models. DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    default = models.BooleanField("За замовчуннями", default=False)

    class Meta:
        verbose_name = "Адреса"
        verbose_name_plural = "Адреси"

    def __str__(self):
        return f"{self.city}, {self.street} {self.number}"
