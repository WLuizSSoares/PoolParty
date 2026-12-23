from django.contrib import admin
from .models import Casa
from .models import Cliente
from .models import Reserva

class ReservaAdmin(admin.ModelAdmin):
    list_display = ("id", "casa", "cliente", "data_inicio", "data_fim", "status")

admin.site.register(Casa)
admin.site.register(Cliente)
admin.site.register(Reserva, ReservaAdmin)