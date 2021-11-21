from django.views import generic
from django.urls import reverse
from django.shortcuts import render
from .models import Agendamento

def index_agenda(request):
    context = {}
    return render(request, 'agendamentos/index_agenda.html', context)

class AgendamentoCreateView(generic.CreateView):
    model = Agendamento
    template_name = 'agendamentos/create.html'
    fields = ['name', 'ingredients', 'preparation', 'poster_url']

    def get_success_url(self):
        return reverse('agendamentos:index_agenda',) # args=(self.object.id, ))