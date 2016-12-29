from django.db import models

from django.utils.timezone import now


class EbookDescarga(models.Model):
    nombre = models.CharField(max_length=250)
    email = models.EmailField(max_length=250, unique=True)
    fecha = models.DateTimeField(default=now)
