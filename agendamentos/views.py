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

def is_aplicador(user):
    return user.groups.filter(name='aplicador').exists()

def is_pre_or_aplicador(user):
    return user.groups.filter(name='aplicador').exists() or user.groups.filter(name='pre_aplicador').exists()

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


def AgendamentoSelectPosto(request, pk):

    agendamento = get_object_or_404(Agendamento, id=pk)
    estoque = Estoque.objects.filter(
        vacinas_id = agendamento.vacinas_id,
        quantidade__gt = 0,
    )

    if request.method == 'POST':
        posto = request.POST['posto']
        agendamento.postos_de_vacinacao_id = get_object_or_404(PostosDeVacinacao, id=int(posto))
        agendamento.save()
        estoque = get_object_or_404(Estoque, postos_de_vacinacao_id = int(posto), vacinas_id=agendamento.vacinas_id)
        estoque.quantidade -= 1
        estoque.save()

        return HttpResponseRedirect(reverse('agendamentos:select_timeslot_agenda', args=(agendamento.id,)))

    return render(request, 'agendamentos/select_posto.html', context={'pk': pk, 'estoque': estoque})

def AgendamentoCreateView(request):
    args = {}

    if request.method == 'POST':
        form = AgendamentoForm(request.POST, instance=request.user)
        if form.is_valid():
            dia = form.cleaned_data['dia']
            #timeslot = form.cleaned_data['timeslot']
            paciente = Paciente(usuario_id=request.user)
            vacina = form.cleaned_data['vacinas_id']
            #pvi = form.cleaned_data['postos_de_vacinacao_id']
            agenda = Agendamento(dia=dia, paciente_id=paciente, vacinas_id=vacina)
            agenda.save()
            return HttpResponseRedirect(reverse('agendamentos:select_posto', args=(agenda.id,) ))
    else:
        form = AgendamentoForm()

    args['form'] = form
    return render(request, 'agendamentos/create.html', args)

class AgendamentoListView(generic.ListView):
    model = Agendamento
    template_name = 'agendamentos/list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object_list'] = context['object_list'].order_by('dia', 'timeslot')
        return context


class AgendamentoDeleteView(generic.DeleteView):
    model = Agendamento
    template_name = 'agendamentos/delete.html'

    def get_success_url(self):
        
        #evil hack
        agendamento = get_object_or_404(Agendamento, id=self.kwargs.get('pk'))
        vacina = agendamento.vacinas_id
        posto = agendamento.postos_de_vacinacao_id
        estoque = get_object_or_404(Estoque, postos_de_vacinacao_id = posto, vacinas_id=agendamento.vacinas_id)
        estoque.quantidade += 1
        print(estoque)
        estoque.save()

        return reverse('agendamentos:list_agenda')


class VacineiListView(generic.ListView):
    model = Vacinei
    template_name = 'vacinei_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object_list'] = context['object_list'].order_by('agendamento_id__dia', 'agendamento_id__timeslot')
        return context

@login_required
@user_passes_test(is_pre_or_aplicador)
def homepage_aplicador(request):
    context = {}
    return render(request, 'aplicadores/homepage.html', context)


@login_required
@user_passes_test(is_aplicador, login_url='../../accounts/update_aplicador')
def list_aplicador(request):
    context = {}    
    return render(request, 'aplicadores/index.html', context)


class AplicadorListView(generic.ListView):
    model = Agendamento
    template_name = 'aplicadores/list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object_list'] = context['object_list'].order_by('dia', 'timeslot')
        return context

class AplicadorDeleteView(generic.DeleteView):
    model = Agendamento
    template_name = 'aplicadores/delete.html'

    def get_success_url(self):
        
        #evil hack
        agendamento = get_object_or_404(Agendamento, id=self.kwargs.get('pk'))
        vacina = agendamento.vacinas_id
        posto = agendamento.postos_de_vacinacao_id
        estoque = get_object_or_404(Estoque, postos_de_vacinacao_id = posto, vacinas_id=agendamento.vacinas_id)
        estoque.quantidade += 1
        print(estoque)
        estoque.save()

        return reverse('agendamentos:vacinas_agendadas')


class AplicadorVacineiListView(generic.ListView):
    model = Vacinei
    template_name = 'aplicadores/vacinei_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['object_list'] = context['object_list'].order_by('agendamento_id__dia', 'agendamento_id__timeslot')
        return context

class EstoqueListView(generic.ListView):
    model = Estoque
    template_name = 'aplicadores/estoque_list.html'


class VacineiCreateView(generic.CreateView):
    model = Vacinei
    template_name = 'aplicadores/vacinei_create.html'
    fields = ['agendamento_id', 'aplicador_id']
    
    def get_success_url(self):
        return reverse('agendamentos:vacinas_agendadas',)


def VacineiCreateView3(request, pk):
    
    agendamento = get_object_or_404(Agendamento, id=pk)

    if request.method == 'POST':
        aplicador = get_object_or_404(Aplicador, usuario_id=request.user.id)
        vacinei = Vacinei(agendamento_id=agendamento, aplicador_id = aplicador)
        vacinei.save()
        agendamento.visivel = False
        agendamento.save()
        return HttpResponseRedirect(reverse('agendamentos:vacinas_agendadas'))

    return render(request, 'aplicadores/vacinei_create.html', context={'agendamento':agendamento})

class VacinaListView(generic.ListView):
    model = Vacinas
    template_name = 'agendamentos/vacina_list.html'


    # if request.method == 'POST':
    #     form = VacineiForm(request.POST, instance=request.user)
    #     if form.is_valid():
    #         aplicador = Aplicador(usuario_id=request.user)
    #         agendamento
            
    #         vacinei = Vacinei(agendamento_id = agendamento, aplicador_id = aplicador)
    #         #agenda = Agendamento(dia=dia, paciente_id=paciente, vacinas_id=vacina, postos_de_vacinacao_id=pvi)
    #         #agenda.save()
    #         return HttpResponseRedirect(reverse('agendamentos:select_timeslot_agenda', args=(agenda.id,) ))
    # else:
    #     form = AgendamentoForm()

    # args['form'] = form
    # return render(request, 'agendamentos/create.html', args)