from django.forms import ModelForm, widgets
from .models import Agendamento, Vacinei

class AgendamentoForm(ModelForm):
    class Meta:
        model = Agendamento
        fields = [
            'dia',
            'vacinas_id',
            'postos_de_vacinacao_id'
        ]
        labels = {
            'dia': 'Data',
            'vacinas_id': 'Vacina',
            'postos_de_vacinacao_id': 'Posto de Vacinação',
        }
        widgets = {
            'dia': widgets.DateInput(
                format=('%d-%m-%Y'),
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Escolha uma data',
                    'type': 'date'
                }
            ),
        }

class VacineiForm(ModelForm):
    class Meta:
        model = Vacinei
        fields = []
        labels = {}