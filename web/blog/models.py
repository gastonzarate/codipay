from django.db import models

# Create your models here.
class Suscripto(models.Model):
    #Suscripto
    email = models.CharField(max_length=60)
    confirmed = models.NullBooleanField(default=False,)
    def __str__(self):
        return self.email