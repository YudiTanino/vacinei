from django.contrib import admin

from .models import *
# register your models here.
admin.site.register(Paciente)
admin.site.register(Agendamento)
admin.site.register(Vacinas)
admin.site.register(PostosDeVacinacao)
