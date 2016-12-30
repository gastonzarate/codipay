from django.db import models
from authemail.models import EmailUserManager, EmailAbstractUser

class MyUser(EmailAbstractUser):
    # Custom fields
    company = models.CharField(max_length=254)

    # Required
    objects = EmailUserManager()