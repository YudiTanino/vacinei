from django.forms import ModelForm, widgets, CharField, EmailField
from agendamentos.models import Paciente, Aplicador

class CompleteSignupPaciente(ModelForm):
    class Meta:
        model = Paciente
        fields = [
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf'
        ]
        labels = {
            'nome': 'Nome',
            'data_de_nascimento': 'Data de Nascimento',
            'sexo': 'Sexo',
            'cpf': 'CPF',
        }
        widgets = {
            'data_de_nascimento': widgets.DateInput(
                format=('%d-%m-%Y'),
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Escolha uma data',
                    'type': 'date'
                }
            ),
        }
        
class CompleteSignupAplicador(ModelForm):
    class Meta:
        model = Aplicador
        fields = [
            'nome',
            'data_de_nascimento',
            'sexo',
            'cpf',
            'crm',
            'postos_de_vacinacao_id'
        ]
        labels = {
            'nome': 'Nome',
            'data_de_nascimento': 'Data de Nascimento',
            'sexo': 'Sexo',
            'cpf': 'CPF',
            'crm': 'CRM',
            'postos_de_vacinacao_id': 'Posto de vacinação que está associado'
        }
        widgets = {
            'data_de_nascimento': widgets.DateInput(
                format=('%d-%m-%Y'),
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Escolha uma data',
                    'type': 'date'
                }
            ),
        }