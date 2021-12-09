from rest_framework import serializers
from agendamentos.models import *

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = [
            'usuario_id',
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf',
            ]

class AgendamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agendamento
        fields = [
            'dia',
            'timeslot',
            'paciente_id',
            'vacinas_id',
            'postos_de_vacinacao_id',
            ]

class VacinasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacinas
        fields = [
            'nome',
            'numero_de_doses',
            'bula',
            'intervalo_doses',
            ]

class EstoqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estoque
        fields = [
            'quantidade',
            'vacinas_id',
            'postos_de_vacinacao_id',
            ]

class PostosDeVacinacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostosDeVacinacao
        fields = [
            'nome',
            'endereco',
            ]

class VacineiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vacinei
        fields = [
            'agendamento_id',
            'aplicador_id',
            ]

class AplicadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aplicador
        fields = [
            'usuario_id',
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf',
            'crm',
            'postos_de_vacinacao_id',
            ]