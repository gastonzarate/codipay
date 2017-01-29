from __future__ import absolute_import
from django.utils.translation import ugettext_lazy as _
import binascii
import os

from django.db import models
from django.contrib.auth.models import User

def _generate_code():
    return binascii.hexlify(os.urandom(20))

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


class Perfil(models.Model):
    user = models.OneToOneField(User)
    company = models.CharField(max_length=254)
    photo = models.ImageField(upload_to='user/photos', blank=True, null=True)
    plan = models.ForeignKey(Plan, null=True, blank=True)
    verified_email = models.NullBooleanField(default=True,blank=True,null=True)
    code = models.CharField(_('code'), max_length=40, primary_key=True)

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

    def set_code(self):
        self.code = _generate_code()

