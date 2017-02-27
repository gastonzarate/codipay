from django.db import models

# Create your models here.
class Suscripto(models.Model):
    #Suscripto
    email = models.CharField(max_length=60)
    confirmed = models.NullBooleanField(default=False)
    subscribe_email = models.NullBooleanField(default=True)

    def get_code(self):
        return abs(hash(self.email))

    def __str__(self):
        return self.email

    def activate_email(self):
        self.confirmed=True
        self.save()
        return self



class CodeValidatorBlog(models.Model):
    code = models.CharField(max_length=40, primary_key=True)
    susciptor = models.ForeignKey(Suscripto)
