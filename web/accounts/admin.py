from __future__ import absolute_import
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.utils.translation import ugettext, ugettext_lazy as _


from accounts.models import Plan

class AdminDefault(admin.ModelAdmin):
    pass

admin.site.unregister(get_user_model())
admin.site.register(get_user_model(), AdminDefault)
admin.site.register(Plan, AdminDefault)
