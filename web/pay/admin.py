from django.contrib import admin
from pay.models import SubscrCancel,SubscrEot,SubscrSignup,Customer

# Register your models here.

admin.site.register(Customer)
admin.site.register(SubscrSignup)
admin.site.register(SubscrEot)
admin.site.register(SubscrCancel)