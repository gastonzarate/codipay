from django.contrib import admin
from share.models import *

class AdminDefault(admin.ModelAdmin):
    pass

admin.site.register(Offer,AdminDefault)
admin.site.register(ClientOffer,AdminDefault)
admin.site.register(Finished,AdminDefault)
admin.site.register(LimitCustomer,AdminDefault)
admin.site.register(Active,AdminDefault)
admin.site.register(CouponOffer,AdminDefault)
admin.site.register(Obtained,AdminDefault)
admin.site.register(Used,AdminDefault)
