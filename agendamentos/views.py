from django.views import generic
from django.urls import reverse
from django.shortcuts import render
from django.http import HttpResponseRedirect
from .models import *
from .forms import *


def index_agenda(request):
    context = {}
    return render(request, 'agendamentos/index_agenda.html', context)


# class AgendamentoCreateView(generic.CreateView):
#     model = Agendamento
#     template_name = 'agendamentos/create.html'
#     form_class = AgendamentoForm

#     def get_success_url(self):
#         return reverse('agendamentos:index_agenda',) # args=(self.object.id, ))

def AgendamentoCreateView(request):
    args = {}

    if request.method == 'POST':
        form = AgendamentoForm(request.POST, instance=request.user)
        if form.is_valid():
            dia = form.cleaned_data['dia']
            timeslot = form.cleaned_data['timeslot']
            print(request.user.id)
            paciente = Paciente(usuario_id=request.user)
            print(paciente)
            vacina = form.cleaned_data['vacinas_id']
            pvi = form.cleaned_data['postos_de_vacinacao_id']
            agenda = Agendamento(dia=dia, timeslot=timeslot, paciente_id=paciente, vacinas_id=vacina, postos_de_vacinacao_id=pvi)
            agenda.save()
            return HttpResponseRedirect(reverse('agendamentos:list_agenda'))
    else:
        form = AgendamentoForm()

    args['form'] = form
    return render(request, 'agendamentos/create.html', args)

class VacineiCreateView(generic.CreateView):
    model = Vacinei
    template_name = 'agendamentos/vacinei_create.html'
    fields = ['agendamento_id', 'aplicador_id']
    
    def get_success_url(self):
        return reverse('agendamentos:index_agenda',)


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

