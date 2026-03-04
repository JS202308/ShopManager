from django.db import models
from django.utils.text import slugify
from django.urls import reverse

# Create your models here.

class Category(models.Model):
    name = models.CharField("Назва", max_length=50)
    
    def __str__(self):
        return self.name



class Product(models.Model):
    name = models.CharField("Назва", max_length=255)
    categories = models.ManyToManyField(Category, verbose_name="Kareropiï")
    slug = models.SlugField(verbose_name="Унікальне посилання на товар", unique=True)
    description = models.CharField("Oпuc", max_length=2000)
    quantity = models.PositiveIntegerField("Кількість товару", default=1)

    def save(self, *args, **kwargs):           
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('products:product_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return f"Товар: {self.name} ({self.slug})"


class Image(models.Model) :
    product = models.ForeignKey(Product, on_delete=models. SET_NULL, verbose_name="Toвар", related_name="images", null=True)
    img = models.ImageField("Фото товару", upload_to=".")

    def __str__(self):
        return f"{self.product} - {self.img.name}"