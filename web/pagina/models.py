from django.db import models

# Create your models here.

class Codigoqr(models.Model):
    nombrenegocio = models.CharField(max_length=254)
    ciudad = models.CharField(max_length=254)
    descripcion = models.CharField(max_length=500)
