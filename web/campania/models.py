from django.db import models
from accounts.models import MyUser
from django.core.urlresolvers import reverse


#Facebook, Twitter, Google+, LinkedIn, Instagram
class RedSocial(models.Model):
    nombre = models.CharField(max_length=50)
    codigo_compartir = models.TextField()

#Cupon, Archivo
class TipoCampania(models.Model):
    nombre = models.CharField(max_length=30)


class EstadoCampania(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=254)

    def esCreada(self):
        return False

    def esActiva(self):
        return False

    def esFinalizada(self):
        return False


class Creada(EstadoCampania):

    def esCreada(self):
        return True


class Activa(EstadoCampania):

    def esActiva(self):
        return True

class Finalizada(EstadoCampania):

    def esFinalizada(self):
        return True

class Campania(models.Model):
    user = models.ForeignKey(MyUser)
    nombre = models.CharField(max_length=254)
    mensaje = models.CharField(max_length=110)
    redes_sociales = models.ManyToManyField(RedSocial)
    conversiones = models.IntegerField()
    fecha_inicio = models.DateField()
    fecha_finalizacion = models.DateField()
    max_ventas = models.IntegerField(null=True)
    url_pagina_compartir = models.URLField()
    url_terminos_condiciones = models.URLField()
    url_politica_privacidad = models.URLField()
    url_aviso_legal = models.URLField()
    tipo_campania = models.ForeignKey(TipoCampania)
    estado_campania = models.ForeignKey(EstadoCampania)
    archivo = models.FileField(upload_to='user/files/', blank=True, null=True)
    archivo_url = models.URLField(null=True)
    fondo = models.ImageField(upload_to='user/campanias/fondo/', blank=True, null=True)
    logo = models.ImageField(upload_to='user/campanias/logo/', blank=True, null=True)


class CuponCampania(models.Model):
    campania = models.ForeignKey(Campania)
    cupon = models.IntegerField()
    nombre_beneficiario = models.CharField(max_length=254)
    email_beneficiario = models.EmailField()
    usado = models.BooleanField(default=False)




