from django.forms import ModelForm, widgets
from .models import Agendamento

class AgendamentoForm(ModelForm):
    class Meta:
        model = Agendamento
        fields = [
            'dia',
            'timeslot',
            'vacinas_id',
            'postos_de_vacinacao_id'
        ]
        labels = {
            'dia': 'Data',
            'timeslot': 'Horário',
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