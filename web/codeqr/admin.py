from django.contrib import admin
from codeqr.models import *

class AdminDefault(admin.ModelAdmin):
    pass

admin.site.register(Commerce,AdminDefault)
admin.site.register(Promotion,AdminDefault)
admin.site.register(ClientPromotion,AdminDefault)
admin.site.register(Finished,AdminDefault)
admin.site.register(LimitCustomer,AdminDefault)
admin.site.register(Active,AdminDefault)
admin.site.register(CouponPromotion,AdminDefault)
admin.site.register(Obtained,AdminDefault)
admin.site.register(Used,AdminDefault)
