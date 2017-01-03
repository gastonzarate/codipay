from __future__ import absolute_import
from django.db import models
from django.utils.translation import ugettext_lazy as _
from authemail.models import EmailAbstractUser, EmailUserManager
from payments.models import Plan

class MyUser(EmailAbstractUser):
    # Custom fields
    company = models.CharField(max_length=254)
    photo = models.ImageField(upload_to='user/photos/', blank=True, null=True)
    plan = models.ForeignKey(
        Plan,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    stripe_customer_id = models.CharField(max_length=255, null=True)

    # Required
    objects = EmailUserManager()

    def photo_url(self):
        if not self.photo or not hasattr(self.photo, 'url'):
            '''You need to add a deafault photo'''
            return '/static/Images/default_photo.png'
        return self.photo.url

    def get_full_name(self):
        return u'{0} {1}'.format(self.first_name, self.last_name)

class VerifiedUserManager(EmailUserManager):
    def get_queryset(self):
        return super(VerifiedUserManager, self).get_queryset().filter(
            is_verified=True)


class VerifiedUser(MyUser):
    objects = VerifiedUserManager()

    class Meta:
        proxy = True
