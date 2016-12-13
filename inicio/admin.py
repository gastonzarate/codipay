from django.contrib import admin
from inicio.models import Pagina,Grupo,Cliente
# Register your models here.
class AdminCliente(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'fecha', 'habilitado', 'cantidad_referencias', 'premium')
    list_filter = ('fecha', 'habilitado', 'premium')
    ordering = ('-fecha')
    search_fields = ('email', 'nombre')

    class Meta:
        model = Cliente

class AdminPagina(admin.ModelAdmin):
    pass

class AdminGrupo(admin.ModelAdmin):
    pass

admin.site.register(Cliente,AdminCliente)
admin.site.register(Pagina,AdminPagina)
admin.site.register(Grupo,AdminGrupo)