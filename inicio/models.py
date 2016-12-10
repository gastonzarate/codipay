from django.db import models
from django.utils.timezone import now

class Grupo(models.Model):
    cantidad_integrantes = models.IntegerField()

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(max_length=254,unique=True)
    fecha = models.DateTimeField(default=now)
    habilitado = models.BooleanField(default=False)
    codigo = models.BigIntegerField(unique=True)
    premium = models.BooleanField(default=False)
    verificacion = models.BigIntegerField(unique=True)
    grupo = models.ForeignKey(Grupo)


    class Admin:
        list_display = ('nombre','email','fecha','habilitado','cantidad_referencias','premium')
        list_filter = ('fecha','habilitado','premium')
        ordering = ('-fecha')
        search_fields = ('email','nombre')

class Pagina(models.Model):
    url = models.CharField(max_length=100,unique=True,)
    class Admin:
        pass