from __future__ import absolute_import
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.utils.translation import ugettext, ugettext_lazy as _

from authemail.admin import EmailUserAdmin

from account.models import VerifiedUser

class MyUserAdmin(EmailUserAdmin):
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name')}),
        ('Permissions', {'fields': ('is_active', 'is_staff',
                                       'is_superuser', 'is_verified',
                                       'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
        ('Custom info', {'fields': ('date_of_birth',)}),
    )

class VerifiedUserAdmin(MyUserAdmin):
    def has_add_permission(self, request):
        return False


admin.site.unregister(get_user_model())
admin.site.register(get_user_model(), MyUserAdmin)
admin.site.register(VerifiedUser, VerifiedUserAdmin)



# Register your models here.
# class AdminCliente(admin.ModelAdmin):
#     list_display = ('nombre', 'email', 'fecha', 'habilitado', 'premium', 'grupo')
#     list_filter = ('fecha', 'habilitado', 'premium','grupo')
#     ordering = ('-fecha',)
#     search_fields = ('email', 'nombre')
#
#     class Meta:
#         model = Cliente
#
#
# class AdminGrupo(admin.ModelAdmin):
#     pass
#
# admin.site.register(Cliente,AdminCliente)
# admin.site.register(Grupo,AdminGrupo)