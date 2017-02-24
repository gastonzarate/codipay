from django.contrib import admin

# Register your models here.
from blog.models import Suscripto


class AdminDefault(admin.ModelAdmin):
    pass

admin.site.register(Suscripto,AdminDefault)