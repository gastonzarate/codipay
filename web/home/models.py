from django.db import models
#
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
    image = models.ImageField(upload_to='support/photos', blank=True, null=True)
    motive = models.ForeignKey(Motive)

    def image_url(self):
        if not self.image or not hasattr(self.image, 'url'):
            '''You need to add a default photo'''
            return '/static/Images/default_photo.png'
        return self.image.url
