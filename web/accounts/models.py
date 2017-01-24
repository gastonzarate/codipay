from __future__ import absolute_import
from django.db import models
from authemail.models import EmailAbstractUser, EmailUserManager


class Plan(models.Model):
    name = models.CharField(max_length=30)

    def isInicia(self):
        return (self.name == "Inicia")

    def isCrece(self):
        return (self.name == "Crece")

    def isEscala(self):
        return (self.name == "Escala")

    def __str__(self):
        return self.name


class MyUser(EmailAbstractUser):
    # Custom fields
    company = models.CharField(max_length=254)
    photo = models.ImageField(upload_to='user/photos', blank=True, null=True)
    plan = models.ForeignKey(Plan, null=True, blank=True)


    # Required
    objects = EmailUserManager()

    def photo_url(self):
        if not self.photo or not hasattr(self.photo, 'url'):
            '''You need to add a default photo'''
            return '/static/Images/default_photo.png'
        return self.photo.url

    def get_full_name(self):
        return u'{0} {1}'.format(self.first_name, self.last_name)

    def get_first_name(self):
        return "%s" %self.first_name

    def get_name_plan(self):
        if self.plan ==None or self.plan.isInicia():
            return "Cuenta Gratuita"
        else:
            return "Cuenta Premium"

class VerifiedUserManager(EmailUserManager):
    def get_queryset(self):
        return super(VerifiedUserManager, self).get_queryset().filter(
            is_verified=True)


class VerifiedUser(MyUser):
    objects = VerifiedUserManager()

    class Meta:
        proxy = True
