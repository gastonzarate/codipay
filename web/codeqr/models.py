from django.utils.crypto import random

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

    def __str__(self):
        return self.name


class Obtained(StateCouponPromotion):
    def isObtained(self):
        return True


class Used(StateCouponPromotion):
    def isUsed(self):
        return True



class Promotion(models.Model):
    #Promotion
    commerce = models.ForeignKey(Commerce)
    promotion = models.CharField(max_length=60)
    description_promotion = models.CharField(max_length=90, blank=True,null=True)
    status = models.ForeignKey(StatePromotion)
    #Image
    background = models.ImageField(upload_to='user/backgrounds', blank=True, null=True)
    logo = models.ImageField(upload_to='user/logos', blank=True, null=True)


    def get_background_url(self):
        if not self.background or not hasattr(self.background, 'url'):
            '''Default image background'''
            return '/static/Images/background_example3.jpg'
        return self.background.url

    def get_logo_url(self):
        if not self.logo or not hasattr(self.logo, 'url'):
            '''Default image logo'''
            return '/static/Images/Logo_Final_Codi.jpg'
        return self.logo.url

    def __str__(self):
        return self.promotion

    def get_hex(self):
        return hex(self.id+1000)[2:]



class CouponPromotion(models.Model):
    name = models.CharField(max_length=254)
    email = models.EmailField(max_length=254)
    date = models.DateTimeField(auto_now_add=True, blank=True)
    status = models.ForeignKey(StateCouponPromotion)
    promotion = models.ForeignKey(Promotion)
    code = models.CharField(max_length=30)

    def set_code(self):
        self.code = hex((self.id *2)+random.randrange(start=1,stop=100)  + 1439)[2:]

    def __str__(self):
        return self.code