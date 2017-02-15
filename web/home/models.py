from django.db import models
from s3direct.fields import S3DirectField

class Motive(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def is_technical(self):
        return (self.name=='Consulta Tecnica')

    def is_commercial(self):
        return (self.name=='Consulta Comercial')

class Contact(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = S3DirectField(dest='example_destination', blank=True, null=True)
    motive = models.ForeignKey(Motive)

    def __str__(self):
        return self.title

    def image_url(self):
        if not self.image:
            '''You need to add a default photo'''
            return ''
        return self.image.url
