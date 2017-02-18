from django.db import models
from accounts.models import MyUser
from django.core.urlresolvers import reverse


#Facebook, Twitter, Google+, LinkedIn, Instagram
class RedSocial(models.Model):
    nombre = models.CharField(max_length=50)
    codigo_compartir = models.TextField()

    def __str__(self):
        return self.nombre.capitalize()

#Cupon, Archivo
class TipoCampania(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre

class EstadoCampania(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=254)

    def __str__(self):
        return self.nombre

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



class BotonCampania(models.Model):
    texto = models.CharField(max_length=50,default='')
    estilo = models.TextField(default='')


class Campania(models.Model):
    user = models.ForeignKey(MyUser,blank=True, null=True)
    nombre = models.CharField(max_length=254)
    mensaje = models.CharField(max_length=110)
    redes_sociales = models.ManyToManyField(RedSocial)
    conversiones = models.IntegerField(blank=True, null=True)
    fecha_inicio = models.DateField(blank=True, null=True)
    fecha_finalizacion = models.DateField(blank=True, null=True)
    max_ventas = models.IntegerField(blank=True, null=True)
    url_pagina_compartir = models.URLField()
    url_terminos_condiciones = models.URLField(blank=True, null=True)
    url_politica_privacidad = models.URLField(blank=True, null=True)
    url_aviso_legal = models.URLField(blank=True, null=True)
    tipo_campania = models.ForeignKey(TipoCampania)
    estado_campania = models.ForeignKey(EstadoCampania, blank=True, null=True)
    archivo = models.FileField(upload_to='user/files/', blank=True, null=True)
    archivo_url = models.URLField(blank=True, null=True)
    fondo = models.ImageField(upload_to='user/campanias/fondo/', blank=True, null=True)
    logo = models.ImageField(upload_to='user/campanias/logo/', blank=True, null=True)
    boton = models.ForeignKey(BotonCampania, null=True, blank=True)


class CuponCampania(models.Model):
    campania = models.ForeignKey(Campania)
    cupon = models.IntegerField()
    nombre_beneficiario = models.CharField(max_length=254)
    email_beneficiario = models.EmailField()
    usado = models.BooleanField(default=False)





