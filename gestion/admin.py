from django.contrib import admin
from .models import Voluntario, Evento

@admin.register(Voluntario)
class VoluntarioAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "email", "telefono", "fecha_registro")
    search_fields = ("nombre", "email")
    list_filter = ("fecha_registro",)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "fecha")
    search_fields = ("titulo",)
    list_filter = ("fecha",)
    filter_horizontal = ("voluntarios",)
