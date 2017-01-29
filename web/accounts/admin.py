from __future__ import absolute_import
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.base_user import BaseUserManager
from django.utils import timezone
from django.utils.translation import ugettext, ugettext_lazy as _


from accounts.models import Plan

class AdminDefault(admin.ModelAdmin):
    pass



admin.site.register(get_user_model(), AdminDefault)
admin.site.register(Plan, AdminDefault)
