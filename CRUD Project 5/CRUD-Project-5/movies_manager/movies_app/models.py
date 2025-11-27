from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    rating = models.FloatField()
    poster = models.ImageField(upload_to="posters/", blank=True, null=True)

    def __str__(self):
        return self.name