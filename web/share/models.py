from django.conf import settings
from django.utils.timezone import now
from s3direct.fields import S3DirectField
from accounts.models import MyUser as User
from django.db import models


class UserShare(models.Model):
    #User
    user = models.ForeignKey(User)
    name = models.CharField(max_length=254)
    address = models.CharField(max_length=254, blank=True, null=True)
    #Logo
    logo = S3DirectField(dest='codipay', blank=True, null=True)
    # Facebook
    facebook_page = models.CharField(max_length=254, blank=True, null=True)
    # Twitter
    twitter_page = models.CharField(max_length=254, blank=True, null=True)
    #Youtube
    youtube_channel = models.CharField(max_length=254,blank=True,null=True)

    def set_user(self,user):
        self.user = user

    def get_user(self):
        return self.user

    def get_logo(self):
        return self.logo

    def get_user(self):
        return self.user

    def get_name(self):
        return self.name

    def get_address(self):
        return self.address

    def get_facebook_page(self):
        return self.facebook_page

    def get_twitter_page(self):
        return self.twitter_page

    def get_youtube_channel(self):
        return self.youtube_channel

    def get_logo_url(self):
        if not self.logo:
            '''Default image logo'''
            return '/static/Images/Logo_Final_Codi.jpg'
        return self.logo


    def __str__(self):
        return self.name_commerce


class StateOffer(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    class Meta:
        abstract=True

    def __str__(self):
        return self.name

    def is_active(self):
        return False

    def is_finished(self):
        return False

    def is_limit_customer(self):
        return False

    def verify_date(self,offer):
        pass

    def finished(self,offer):
        pass

    def active(self,offer):
        pass

class Active(StateOffer):
    def verify_date(self, offer):
        if not offer.is_date_valid():
            offer.set_status(Finished.objects.all().first())
            offer.save()

    def is_active(self):
        return True

    def finished(self,offer):
        offer.set_status(Finished.objects.all().first())
        offer.save()

class Finished(StateOffer):

    def is_finished(self):
        return True

    def active(self,offer):
        offer.set_status(Active.objects.all().first())

class LimitCustomer(StateOffer):

    def is_limit_customer(self):
        return True


class StateCouponPromotion(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    class Meta:
        abstract = True

    def is_obtained(self):
        return False

    def is_used(self):
        return False

    def __str__(self):
        return self.name


class Obtained(StateCouponPromotion):

    def isObtained(self):
        return True

class Used(StateCouponPromotion):
    def isUsed(self):
        return True

class SocialNetwork(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

class Promotion(models.Model):
    #Description
    user_share = models.ForeignKey(UserShare)
    name= models.CharField(max_length=60)
    description = models.CharField(max_length=90, blank=True,null=True)
    #List social networks
    social_networks = models.ManyToManyRel(SocialNetwork)
    #Advanced options
    date_finish = models.DateField(settings.DATE_INPUT_FORMATS,blank=True,null=True)
    total_coupons = models.PositiveIntegerField(default=0)
    max_coupons = models.PositiveIntegerField(blank=True,null=True)
    terms_and_conditions = models.TextField(max_length=5000,blank=True,null=True)
    hashtag_twitter = models.CharField(max_length=25, blank=True, null=True)
    check_email = models.BooleanField(default=False)
    #Images
    background = S3DirectField(dest='codipay', blank=True,null=True)

    class Meta:
        abstract = True

    def get_max_coupons(self):
        return self.max_coupons

    def get_name(self):
        return self.name

    def get_date_finish(self):
        return self.date_finish

    def __str__(self):
        return self.name

    def get_background_url(self):
        if not self.background:
            '''Default image background'''
            return '/static/Images/background_example3.jpg'
        return self.background

    def get_hex(self):
        return hex(self.id+1000)[2:]

    def is_date_valid(self):
        if self.date_finish != None:
            days_now = (now().date() - self.date_finish).days
            return (days_now<0)
        else:
            return True

    def verify_date(self):
        self.get_status().verify_date(self)


class Offer(Promotion):
    limit_for_person = models.PositiveIntegerField(null=True, blank=True)
    # Enter date
    enter_data = models.BooleanField(default=True)
    # Status
    status = models.ForeignKey(StateOffer)

    def active(self):
        self.status.active(self)

    def finished(self):
        self.status.finished(self)

    def get_status(self):
        return self.status

    def set_status(self,status):
        self.status=status

    def get_enter_data(self):
        return self.enter_data

    def get_limit_for_person(self):
        return self.limit_for_person

class File(Promotion):
    file = S3DirectField(dest='codipay', blank=True, null=True)
    file_url = models.URLField(blank=True,null=True)
    # Enter date
    enter_data = models.BooleanField(default=False)

    def get_enter_data(self):
        return self.enter_data

    def get_file(self):
        return self.file

    def get_file_url(self):
        self.file_url

class ClientPromotion(models.Model):
    name = models.CharField(max_length=254,)
    email = models.EmailField(max_length=254)
    code = models.CharField(max_length=30)
    verified = models.NullBooleanField(default=False)
    subscribe_email = models.NullBooleanField(default=True)

    def set_code(self):
        self.code = hex(self.id)[2:]

    def __str__(self):
        return self.email

    def activate(self):
        self.verified=True
        self.save()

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
        return self.client_promotion.email


class CodeValidatorClientPromotion(models.Model):
    code = models.CharField(max_length=40, primary_key=True)
    client_promotion = models.ForeignKey(ClientPromotion)
