from django.db import models

# Create your models here.
class Suscripto(models.Model):
    #Suscripto
    name = models.CharField(max_length=60)
    email = models.CharField(max_length=60)

    def __str__(self):
        return self.name

    def __str__(self):
        return self.email