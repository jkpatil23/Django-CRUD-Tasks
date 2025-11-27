from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField(default=0)
    price = models.FloatField()
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to="inventory/", blank=True, null=True)

    def __str__(self):
        return self.name

    @property
    def total_value(self):
        return self.quantity * self.price