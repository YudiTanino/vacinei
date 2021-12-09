from django.db import models
from django.conf import settings
from .lista_horarios import HORARIOS

class Paciente(models.Model):

    SEXO_CHOICES = (
            ("F", "Feminino"),
            ("M", "Masculino"),
            ("N", "Nenhuma das opções")
        )

    usuario_id = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        primary_key=True
    )
    nome = models.CharField(max_length=255)
    data_de_nascimento = models.DateField()
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    cpf = models.CharField(max_length=11)

    def __str__(self):
        return f'{self.nome} - CPF {self.cpf}'

class Agendamento(models.Model):

    dia = models.DateField()
    timeslot = models.IntegerField(choices=HORARIOS, default=0)
    visivel = models.BooleanField(default=True)
    paciente_id = models.ForeignKey(
        'Paciente',
        on_delete=models.CASCADE,
        default=1
    )
    vacinas_id = models.ForeignKey(
        'Vacinas',
        on_delete=models.CASCADE,
    )
    postos_de_vacinacao_id = models.ForeignKey(
        'PostosDeVacinacao',
        on_delete=models.CASCADE,
        null = True,
    )

    def __str__(self):
        return f'{self.paciente_id}: vacina {self.vacinas_id}\n, posto {self.postos_de_vacinacao_id}, dia {self.dia} {HORARIOS[self.timeslot - 1][1]}'

Agendamento.objects.order_by('-timeslot')

class Vacinas(models.Model):
    nome = models.CharField(max_length=255)
    numero_de_doses = models.IntegerField()
    bula = models.TextField(max_length=2048)
    intervalo_doses = models.IntegerField()
    
    def __str__(self):
        return f'{self.nome}'

class Estoque(models.Model):
    quantidade = models.IntegerField()
    vacinas_id = models.ForeignKey(
        'Vacinas',
        on_delete=models.CASCADE,
    )
    postos_de_vacinacao_id = models.ForeignKey(
        'PostosDeVacinacao',
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.postos_de_vacinacao_id}: {self.quantidade} de {self.vacinas_id}'


class PostosDeVacinacao(models.Model):
    nome = models.CharField(max_length=255)
    endereco = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.nome}'

class Vacinei(models.Model):
    
    agendamento_id = models.ForeignKey(
        'Agendamento',
        on_delete = models.CASCADE,
    )
    aplicador_id = models.ForeignKey(
        'Aplicador',
        on_delete = models.CASCADE,
    )

    def __str__(self):
        return f'Vacinei {self.id}: {self.agendamento_id.paciente_id.nome} virou crocodilo por {self.aplicador_id.nome}\n'


class Aplicador(models.Model):
    SEXO_CHOICES = (
        ("M", "Masculino"),
        ("F", "Feminino"),
        ("N", "Nenhuma das opções")
    )

    usuario_id = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        primary_key=True
    )
    nome = models.CharField(max_length=255)
    data_de_nascimento = models.DateField()
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    cpf = models.CharField(max_length=11)
    crm = models.CharField(max_length=8) #contando o traco (12345-XX)
    postos_de_vacinacao_id = models.ForeignKey(
        'PostosDeVacinacao',
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.nome} - CRM {self.crm}'