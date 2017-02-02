from django.db import models

class Motive(models.Model):
    name = models.CharField(max_length=100)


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
