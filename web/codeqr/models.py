    from django.db import models
from accounts.models import MyUser

class Commerce(models.Model):
    #Commerce
    user = models.ForeignKey(MyUser)
    name_commerce = models.CharField(max_length=254)
    city = models.CharField(max_length=254)
    description_commerce = models.CharField(max_length=500, blank=True, null=True)

class StatePromotion(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    def __str__(self):
        return self.nombre

    def isActive(self):
        return False

    def isFinished(self):
        return False


class Active(StatePromotion):

    def isActive(self):
        return True

class Finished(StatePromotion):

    def isFinished(self):
        return True


class Promotion(models.Model):
    #Promotion
    commerce = models.ForeignKey(Commerce)
    promotion = models.CharField(max_length=254)
    description_promotion = models.CharField(max_length=500, blank=True,null=True)
    status = models.ForeignKey(StatePromotion)
    #Image
    background = models.ImageField(upload_to='user/codeqr/backgrounds/', blank=True, null=True)
    logo = models.ImageField(upload_to='user/codeqr/logo/', blank=True, null=True)
    #Clients
    clients = models.ManyToManyField(Client)


    def get_background_url(self):
        if not self.background or not hasattr(self.background, 'url'):
            '''Default image background'''
            return '/static/Images/background_example.jpg'
        return self.background.url

    def get_logo(self):
        if not self.logo or not hasattr(self.logo, 'url'):
            '''Default image logo'''
            return '/static/Images/logo_example.png'
        return self.logo.url


class Client(models.Model):
    name = models.charField(max_length=254)
    email = models.EmailField(max_length=254)
