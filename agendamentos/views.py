from django.views import generic
from django.urls import reverse
from django.shortcuts import render
from .models import Agendamento, Vacinei
from .forms import *

def index_agenda(request):
    context = {}
    return render(request, 'agendamentos/index_agenda.html', context)

class AgendamentoCreateView(generic.CreateView):
    model = Agendamento
    template_name = 'agendamentos/create.html'
    form_class = AgendamentoForm

    def get_success_url(self):
        return reverse('agendamentos:index_agenda',) # args=(self.object.id, ))

class AgendamentoListView(generic.ListView):
    model = Agendamento
    template_name = 'agendamentos/list.html'

class AgendamentoDeleteView(generic.DeleteView):
    model = Agendamento
    template_name = 'agendamentos/delete.html'

    def get_success_url(self):
        return reverse('agendamentos:list_agenda')

class VacineiListView(generic.ListView):
    model = Vacinei
    template_name = 'vacinei_list.html'