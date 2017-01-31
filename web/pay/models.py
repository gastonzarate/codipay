from accounts.models import MyUser as User
from django.db import models

class SubscrStatus(models.Model):
    name = models.CharField(max_length=20)
    description = models.CharField(max_length=50)

    def isSubscrSignup(self):
        return (self.name == "subscr_signup")

    def isSubscrEot(self):
        return (self.name == "subscr_eot")

    def isSubscrCancel(self):
        return (self.name == "subscr_cancel")


class SubscrSignup(SubscrStatus):

    def isSubscrSignup(self):
        return True

class SubscrEot(SubscrStatus):

    def isSubscrEot(self):
        return True

class SubscrCancel(SubscrStatus):

    def isSubscrCancel(self):
        return True


class Customer(models.Model):
    user = models.OneToOneField(User)
    txn_id = models.CharField(max_length=100)
    subscr_id = models.CharField(max_length=150)
    subscr_date = models.DateTimeField()
    subscr_status = models.ForeignKey(SubscrStatus)


