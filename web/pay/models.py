from datetime import timedelta

from django.conf import settings
from django.utils.timezone import now
from django.db import models

class Customer(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,related_name="user_customer", blank=True,null=True)
    subscr_date = models.DateField(auto_now_add=True)
    days = models.IntegerField(default=365)

    def is_finish(self):
        days_now = (now().date() - self.subscr_date).days
        return (days_now>self.days)

    def remaining_days(self):
        return (self.subscr_date - now().date()).days + self.days

    def date_finish(self):
        return (now().date()+timedelta(days=self.remaining_days()))

    def __str__(self):
        return self.user.username if self.user!=None else 'Sin Usuario Asignado'

    def get_user(self):
        return self.user

    def get_subscr_date(self):
        return self.subscr_date

    def get_days(self):
        return self.days

