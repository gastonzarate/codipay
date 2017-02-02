from django.db import models

class Motive(models.Model):
    name = models.CharField(max_length=100)


class Contact(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='support/photos', blank=True, null=True)
    motive = models.ForeignKey(Motive)

