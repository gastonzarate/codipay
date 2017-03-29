from django.conf import settings
from django.core.urlresolvers import reverse
from django.utils.timezone import now
from s3direct.fields import S3DirectField
from accounts.models import MyUser as User
from django.db import models
from model_utils.managers import InheritanceManager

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

    def set_user_share(self,user_share):
        self.user_share.name = user_share.name
        self.user_share.logo = user_share.logo
        self.user_share.facebook_page = user_share.facebook_page
        self.user_share.twitter_page = user_share.twitter_page
        self.user_share.youtube_channel = user_share.youtube_channel
        self.user_share.address = user_share.address

    def get_logo_url(self):
        if not self.logo:
            '''Default image logo'''
            return '/static/share/img/logo_default.jpg'
        return self.logo

    def __str__(self):
        return self.name


class StateOffer(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    objects = InheritanceManager()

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

    def add_coupon(self,offer):
        pass

class Active(StateOffer):

    def is_active(self):
        return True

    def is_finished(self):
        return False

    def is_limit_customer(self):
        return False

    def verify_date(self, offer):
        if not offer.is_date_valid():
            offer.set_status(Finished.objects.all().first())
            offer.save()

    def finished(self,offer):
        offer.set_status(Finished.objects.all().first())
        offer.save()

    def active(self,offer):
        pass

    def add_coupon(self,offer):
        if offer.max_coupons != None and offer.total_coupons >= offer.max_coupons:
            offer.status = Finished.objects.all().first()


class Finished(StateOffer):

    def is_active(self):
        return False

    def is_finished(self):
        return True

    def is_limit_customer(self):
        return False

    def verify_date(self, offer):
        pass

    def finished(self, offer):
        pass

    def active(self,offer):
        offer.set_status(Active.objects.all().first())

    def add_coupon(self, offer):
        pass

class LimitCustomer(StateOffer):

    def is_active(self):
        return False

    def is_finished(self):
        return False

    def is_limit_customer(self):
        return True

    def verify_date(self,offer):
        pass

    def finished(self,offer):
        pass

    def active(self,offer):
        pass

    def add_coupon(self,offer):
        pass


class StateCouponOffer(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    objects = InheritanceManager()

    def is_obtained(self):
        return False

    def is_used(self):
        return False

    def __str__(self):
        return self.name


class Obtained(StateCouponOffer):

    def is_obtained(self):
        return True

class Used(StateCouponOffer):
    def is_used(self):
        return True

class SocialNetwork(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=254)

    def __str__(self):
        return self.name

class Promotion(models.Model):
    #Description
    user_share = models.ForeignKey(UserShare)
    name= models.CharField(max_length=60)
    description = models.CharField(max_length=90, blank=True,null=True)
    #List social networks
    social_networks = models.ManyToManyField(SocialNetwork)
    #Advanced options
    date_finish = models.DateField(settings.DATE_INPUT_FORMATS,blank=True,null=True)
    total_coupons = models.PositiveIntegerField(default=0)
    max_coupons = models.PositiveIntegerField(blank=True,null=True)
    terms_and_conditions = models.TextField(max_length=5000,blank=True,null=True)
    hashtag_twitter = models.CharField(max_length=25, blank=True, null=True)
    check_email = models.BooleanField(default=False)
    color_button = models.CharField(max_length=7, null=True, blank=True)
    #Images
    background = S3DirectField(dest='codipay', blank=True,null=True)

    class Meta:
        abstract = True

    def get_max_coupons(self):
        return self.max_coupons

    def get_name(self):
        return self.name

    def get_check_email(self):
        return self.check_email

    def get_hashtag_twitter(self):
        return self.hashtag_twitter

    def get_color_button(self):
        return self.color_button

    def get_user_share(self):
        return self.user_share

    def get_date_finish(self):
        return self.date_finish

    def get_total_coupons(self):
        return self.total_coupons

    def set_total_coupons(self,total_coupons):
        self.total_coupons= total_coupons

    def __str__(self):
        return self.name

    def get_background_url(self):
        if not self.background:
            '''Default image background'''
            return '/static/share/img/background_default.jpg'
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

    def get_url_relative(self):
        return "/%s"  %self.get_hex()

    def get_url_preview(self):
        return reverse('share_offer_obtained',kwargs={'pk_offer':self.id})

    def add_coupon(self):
        aux = int(self.total_coupons) + 1
        self.total_coupons = aux
        self.status.add_coupon(self)

    def get_description(self):
        return self.description


class Offer(Promotion):
    limit_for_person = models.PositiveIntegerField(null=True, blank=True)
    # Enter date
    enter_data = models.BooleanField(default=True)
    # Status
    status = models.ForeignKey(StateOffer)

    def active(self):
        self.get_status().active(self)

    def set_active(self):
        self.status = Active.objects.all().first()

    def finished(self):
        self.get_status().finished(self)

    def get_status(self):
        return StateOffer.objects.get_subclass(id=self.status.id)

    def set_status(self,status):
        self.status=status

    def get_enter_data(self):
        return self.enter_data

    def get_limit_for_person(self):
        return self.limit_for_person

    def set_offer(self,offer,social_networks):
        self.user_share = offer.user_share
        self.name = offer.name
        self.description = offer.description
        self.date_finish = offer.date_finish
        self.max_coupons = offer.max_coupons
        self.terms_and_conditions = offer.terms_and_conditions
        self.hashtag_twitter = offer.hashtag_twitter
        self.check_email = offer.check_email
        self.background = offer.background
        self.color_button = offer.color_button
        self.limit_for_person = offer.limit_for_person
        self.enter_data = offer.enter_data
        self.social_networks.clear()
        for net in social_networks:
            self.social_networks.add(net)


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

class ClientOffer(models.Model):
    name = models.CharField(max_length=254,)
    email = models.EmailField(max_length=254)
    code = models.CharField(max_length=30)
    verified = models.NullBooleanField(default=False)
    subscribe_email = models.NullBooleanField(default=True)

    def set_subscribe_email(self,subscribe_email):
        self.subscribe_email = subscribe_email

    def get_subscribe_email(self):
        return self.subscribe_email

    def get_verified(self):
        return self.verified

    def get_code(self):
        return self.code

    def get_name(self):
        return self.email

    def get_email(self):
        return self.email

    def set_code(self):
        self.code = hex(self.id+1000)[2:]

    def __str__(self):
        return self.email

    def activate(self):
        self.verified=True
        self.save()

class CouponOffer(models.Model):
    client_offer = models.ForeignKey(ClientOffer,default=None,null=True,blank=True)
    date = models.DateField(auto_now_add=True, blank=True)
    offer = models.ForeignKey(Offer)
    status = models.ForeignKey(StateCouponOffer)
    uses = models.IntegerField(default=0)

    def get_date(self):
        return self.date

    def get_hex(self):
        return hex(self.id + 1000)[2:]

    def get_uses(self):
        return self.uses

    def get_client_offer(self):
        return self.client_offer

    def get_status(self):
        return self.status

    def get_name_client(self):
        return  self.client_promotion.name

    def get_email_client(self):
        return  self.client_promotion.email

    def __str__(self):
        return self.client_promotion.email

    def add_uses(self):
        self.uses = self.uses+1


class CodeValidatorClientOffer(models.Model):
    code = models.CharField(max_length=40, primary_key=True)
    client_offer = models.ForeignKey(ClientOffer)
