from rest_framework import serializers
from agendamentos.models import *

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = ['id',
            'usuario_id',
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf',
            ]

class AgendamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agendamento
        fields = ['id',
            'dia',
            'timeslot',
            'paciente_id',
            'vacinas_id',
            'postos_de_vacinacao_id',
            ]

class VacinasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacinas
        fields = ['id',
            'nome',
            'numero_de_doses',
            'bula',
            'intervalo_doses',
            ]

class EstoqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estoque
        fields = ['id',
            'quantidade',
            'vacinas_id',
            'postos_de_vacinacao_id',
            ]

class PostosDeVacinacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostosDeVacinacao
        fields = ['id',
            'nome',
            'endereco',
            ]

class VacineiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacinei
        fields = ['id',
            'agendamento_id',
            'aplicador_id',
            ]

class AplicadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aplicador
        fields = ['id',
            'usuario_id',
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf',
            'crm',
            'postos_de_vacinacao_id',
            ]