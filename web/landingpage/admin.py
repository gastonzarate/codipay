from django.contrib import admin
from landingpage.models import LandingPageBase

# Register your models here.
class AdminLandingPageBase(admin.ModelAdmin):
    pass

admin.site.register(LandingPageBase,AdminLandingPageBase)
