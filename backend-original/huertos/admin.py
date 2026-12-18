from django.contrib import admin
from .models import Responsable, Huerto, Cultivo, Cuidado, Cosecha

@admin.register(Responsable)
class ResponsableAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "apellido", "correo")
    search_fields = ("nombre", "apellido", "correo")

@admin.register(Huerto)
class HuertoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "ubicacion", "tamano", "responsable")
    search_fields = ("nombre", "ubicacion")

@admin.register(Cultivo)
class CultivoAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "tipo", "fecha_siembra", "estado", "huerto")
    list_filter = ("estado", "tipo")
    search_fields = ("nombre", "tipo")

admin.site.register(Cuidado)
admin.site.register(Cosecha)
