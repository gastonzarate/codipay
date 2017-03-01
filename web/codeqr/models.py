from django.conf import settings
from django.utils.crypto import random
from django.utils.timezone import now
from s3direct.fields import S3DirectField
from accounts.models import MyUser as User
from django.db import models


class Commerce(models.Model):
    #Commerce
    user = models.ForeignKey(User)
    name_commerce = models.CharField(max_length=254)
    city = models.CharField(max_length=254)
    description_commerce = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.name_commerce


class StatePromotion(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    def __str__(self):
        return self.name

    def isActive(self):
        return (self.name == 'Activa')

    def isFinished(self):
        return (self.name == 'Finalizada')

    def isLimitCustomer(self):
        return (self.name == 'Limite Clientes')


class Active(StatePromotion):

    def isActive(self):
        return True

class Finished(StatePromotion):

    def isFinished(self):
        return True

class LimitCustomer(StatePromotion):

    def isLimitCustomer(self):
        return True


class StateCouponPromotion(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    def isObtained(self):
        return (self.name=='Obtenido')

    def isUsed(self):
        return (self.name=='Usado')

    def isLimitUses(self):
        return (self.name=='Limite Usos')

    def __str__(self):
        return self.name


class Obtained(StateCouponPromotion):
    def isObtained(self):
        return True

class Used(StateCouponPromotion):
    def isUsed(self):
        return True

class LimitUses(StateCouponPromotion):
    def isUses(self):
        return True


class Promotion(models.Model):
    #Promotion
    commerce = models.ForeignKey(Commerce)
    promotion = models.CharField(max_length=60)
    description_promotion = models.CharField(max_length=90, blank=True,null=True)
    status = models.ForeignKey(StatePromotion)
    date_finish = models.DateField(settings.DATE_INPUT_FORMATS,blank=True,null=True)
    total_coupons = models.PositiveIntegerField(default=0)
    max_coupons = models.PositiveIntegerField(blank=True,null=True)
    terms_and_conditions = models.TextField(max_length=5000,blank=True,null=True)
    hashtag_twitter = models.CharField(max_length=25,blank=True,null=True)
    limit_for_person = models.PositiveIntegerField(null=True, blank=True)
    #Image
    background = S3DirectField(dest='codipay', blank=True,null=True)
    logo = S3DirectField(dest='codipay', blank=True,null=True)

    def __str__(self):
        return self.promotion

    def get_background_url(self):
        if not self.background:
            '''Default image background'''
            return '/static/Images/background_example3.jpg'
        return self.background

    def get_logo_url(self):
        if not self.logo:
            '''Default image logo'''
            return '/static/Images/Logo_Final_Codi.jpg'
        return self.logo

    def get_hex(self):
        return hex(self.id+1000)[2:]

    def is_date_valid(self):
        if self.date_finish != None:
            days_now = (now().date() - self.date_finish).days
            return (days_now<0)
        else:
            return True

    def verify_date(self):
        if not self.status.isFinished and not self.is_date_valid():
            self.status = Finished.objects.all().first()
            self.save()

class ClientPromotion(models.Model):
    name = models.CharField(max_length=254,)
    email = models.EmailField(max_length=254)
    code = models.CharField(max_length=30)
    verified = models.NullBooleanField(default=False)

    def set_code(self):
        self.code = hex(self.id)[2:]


class CouponPromotion(models.Model):
    client_promotion = models.ForeignKey(ClientPromotion,default=None,null=True,blank=True)
    date = models.DateField(auto_now_add=True, blank=True)
    promotion = models.ForeignKey(Promotion)
    status = models.ForeignKey(StateCouponPromotion)
    uses = models.IntegerField(default=0)

    def get_name_client(self):
        return  self.client_promotion.name

    def get_email_client(self):
        return  self.client_promotion.email

    def __str__(self):
        return self.email


    def __str__(self):
        return self.code


class CodeValidatorClientPromotion(models.Model):
    code = models.CharField(max_length=40, primary_key=True)
    client_promotion = models.ForeignKey(ClientPromotion)
