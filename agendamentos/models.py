from django.db import models
from django.conf import settings

class Paciente(models.Model):
    usuario_id = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        primary_key=True
    )
    nome = models.CharField(max_length=255)
    data_de_nascimento = models.DateField()
    sexo = models.IntegerField()
    cpf = models.CharField(max_length=11)

class Agendamento(models.Model):
    pass

class Vacinas(models.Model):
    pass

# class Agendamento(models.Model):
#     name = models.CharField(max_length=255)
#     ingredients = models.TextField(max_length=2047)
#     preparation = models.TextField(max_length=2047)
#     poster_url = models.URLField(max_length=200, null=True)
#     date = models.DateTimeField(auto_now_add=True)
#     last_edit = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return f'{self.name}'