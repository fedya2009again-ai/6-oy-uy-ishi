from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(default="", blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=155)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.CharField(max_length=122)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images', null=True, blank=True)

    def __str__(self):
        return self.name