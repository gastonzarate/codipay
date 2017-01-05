from django.contrib import admin
from campania.models import Campania, CuponCampania, RedSocial, TipoCampania

# Register your models here.
class AdminCampania(admin.ModelAdmin):
    pass

class AdminRedSocial(admin.ModelAdmin):
    pass

class AdminCuponCampania(admin.ModelAdmin):
    pass


class AdminTipoCampania(admin.ModelAdmin):
    pass


admin.site.register(Campania,AdminCampania)
admin.site.register(RedSocial,AdminRedSocial)
admin.site.register(CuponCampania,AdminCuponCampania)
admin.site.register(TipoCampania,AdminTipoCampania)