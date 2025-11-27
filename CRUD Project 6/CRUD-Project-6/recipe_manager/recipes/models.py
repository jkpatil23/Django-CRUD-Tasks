from django.db import models

class Recipe(models.Model):
    title = models.CharField(max_length=200)
    ingredients = models.TextField()
    steps = models.TextField()
    cooking_time = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='recipes/', blank=True, null=True)

    def __str__(self):
        return self.title