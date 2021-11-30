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

    def __str__(self):
        return f'{self.nome} - cpf {self.cpf}'

class Agendamento(models.Model):
    horario = models.DateTimeField()
    paciente_id = models.ForeignKey(
        'Paciente',
        on_delete=models.CASCADE,
    )
    vacinas_id = models.ForeignKey(
        'Vacinas',
        on_delete=models.CASCADE,
    )
    postos_de_vacinacao_id = models.ForeignKey(
        'PostosDeVacinacao',
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.paciente_id}: vacina {self.vacinas_id}, posto {self.postos_de_vacinacao_id}'

class Vacinas(models.Model):
    nome = models.CharField(max_length=255)
    numero_de_doses = models.IntegerField()
    bula = models.TextField(max_length=2048)
    intervalo_doses = models.IntegerField()
    
    def __str__(self):
        return f'{self.nome}'

class Estoque(models.Model):
    pass

class PostosDeVacinacao(models.Model):
    nome = models.CharField(max_length=255)
    endereco = models.CharField(max_length=255)
    horario_de_funcionamento = models.CharField(max_length=255)
    capacidade_de_pessoas = models.IntegerField()

    def __str__(self):
        return f'{self.nome}'

class Vacinei(models.Model):
    pass

class Aplicador(models.Model):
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