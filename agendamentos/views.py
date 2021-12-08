from django.http import HttpResponseRedirect
from django.views import generic
from django.urls import reverse
from .lista_horarios import HORARIOS
from django.shortcuts import get_object_or_404, render
from .models import *
from .forms import *
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required, user_passes_test


def is_paciente(user):
    return user.groups.filter(name='paciente').exists()

def is_pre_paciente(user):
    return user.groups.filter(name='pre_paciente').exists()

@login_required
@user_passes_test(is_paciente, login_url='../accounts/update_paciente')
def index_agenda(request):
    context = {}    
    return render(request, 'agendamentos/index_agenda.html', context)


def AgendamentoSelectTimeslotView(request, pk):
    timeslot = HORARIOS.copy()

    agendamento = get_object_or_404(Agendamento, id=pk)
    dia = agendamento.dia
    agendamentos_do_dia = Agendamento.objects.filter(
        dia=dia,
        postos_de_vacinacao_id=agendamento.postos_de_vacinacao_id
        ).order_by('timeslot')

    for i in range(len(agendamentos_do_dia)-1):
        print(agendamentos_do_dia[i+1].timeslot)
        timeslot.pop(int(agendamentos_do_dia[i+1].timeslot)-i-1)
        
    if request.method == 'POST':
        horario = request.POST['timeslot']
        agendamento.timeslot = int(horario)
        agendamento.save()
        return HttpResponseRedirect(reverse('agendamentos:index_agenda'))
    return render(request, 'agendamentos/select_timeslot.html', context={'pk': pk, 'horarios': timeslot})

# class AgendamentoCreateView(generic.CreateView):
#     model = Agendamento
#     template_name = 'agendamentos/create.html'
#     form_class = AgendamentoForm

#     def get_success_url(self):
#         return reverse('agendamentos:index_agenda',) # args=(self.object.id, ))

#    def get_success_url(self):
#        return reverse('agendamentos:select_timeslot_agenda', args=(self.object.id, ))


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

