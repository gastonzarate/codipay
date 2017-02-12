from accounts.models import MyUser as User
from django.db import models


class Customer(models.Model):
    user = models.OneToOneField(User)
    subscr_date = models.DateField(auto_now_add=True)


