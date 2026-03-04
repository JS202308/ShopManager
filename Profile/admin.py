from django.contrib import admin

from .models import Address, Customuser

# Register your models here.

admin.site.register([Address, Customuser])