from django.contrib import admin
from ebook.models import EbookDescarga
class AdminEbookDescarga(admin.ModelAdmin):
    list_display = ('nombre','email','fecha')
    list_filter = ('fecha',)
    ordering = ('-fecha',)
    search_fields = ('email','nombre','fecha')

    class Meta:
        model = EbookDescarga

admin.site.register(EbookDescarga,AdminEbookDescarga)
