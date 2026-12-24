from django.db import models

class Icecream(models.Model):
    name = models.CharField(max_length=100)
    flavour = models.CharField(max_length=100)
    type = models.CharField(max_length = 100)
    weight = models.FloatField()
    price = models.FloatField()
    manufacture_date = models.DateField()
    expiry_date = models.DateField()

    def __str__(self):
        return self.name

