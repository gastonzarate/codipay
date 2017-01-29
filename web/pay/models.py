from django.contrib.auth.models import User
from django.db import models

class StatusClient(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

class StatusPay(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)


class Client(models.Model):
    user = models.OneToOneField(User)
    external_reference = models.CharField(max_length=254)
    currency_id = models.CharField(max_length=10)
    status = models.ForeignKey(StatusClient)
    status_pay = models.ForeignKey(StatusPay)




