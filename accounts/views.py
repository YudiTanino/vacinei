from django.shortcuts import render
from django.views import generic
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, User
from agendamentos.models import Paciente, Aplicador
from .forms import CompleteSignupPaciente, CompleteSignupAplicador
# Create your views here.

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = '../../' #reverse_lazy('login')
    template_name = 'accounts/signup.html'

def signup_paciente(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_group = Group.objects.get(name='pre_paciente')
            user.groups.add(user_group)

            return HttpResponseRedirect('../login')
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)

def signup_aplicador(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_group = Group.objects.get(name='pre_aplicador')
            user.groups.add(user_group)
            
            return HttpResponseRedirect('../login')
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)

def completa_cadastro_paciente(request):
    args = {}

    if request.method == 'POST':
        form = CompleteSignupPaciente(request.POST, instance=request.user)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            data = form.cleaned_data['data_de_nascimento']
            sexo = form.cleaned_data['sexo']
            cpf = form.cleaned_data['cpf']
            paciente = Paciente(nome=nome, data_de_nascimento=data, sexo=sexo, cpf=cpf, usuario_id=request.user)
            paciente.save()
            group = Group.objects.get(name='paciente')
            group.user_set.add(paciente.usuario_id)

            old_group = Group.objects.get(name='pre_paciente')
            old_group.user_set.remove(paciente.usuario_id)

            return HttpResponseRedirect(reverse('accounts:update_completo'))
    else:
        form = CompleteSignupPaciente()

    args['form'] = form
    return render(request, 'registration/complete_signup_paciente.html', args)

def completa_cadastro_aplicador(request):
    args = {}

    if request.method == 'POST':
        form = CompleteSignupAplicador(request.POST, instance=request.user)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            data = form.cleaned_data['data_de_nascimento']
            sexo = form.cleaned_data['sexo']
            cpf = form.cleaned_data['cpf']
            crm = form.cleaned_data['crm']
            pvi = form.cleaned_data['postos_de_vacinacao_id']
            aplicador = Aplicador(nome=nome, data_de_nascimento=data, sexo=sexo, cpf=cpf, crm=crm, postos_de_vacinacao_id=pvi, usuario_id=request.user)
            aplicador.save()

            group = Group.objects.get(name='aplicador')
            group.user_set.add(aplicador.usuario_id)

            old_group = Group.objects.get(name='pre_aplicador')
            old_group.user_set.remove(aplicador.usuario_id)

            return HttpResponseRedirect(reverse('accounts:update_completo_aplicador'))
    else:
        form = CompleteSignupAplicador()

    args['form'] = form
    return render(request, 'registration/complete_signup_aplicador.html', args)


def cadastro_completo(request):
    context = {}
    return render(request, 'registration/update_completed.html', context)

def cadastro_completo_aplicador(request):
    context = {}
    return render(request, 'registration/update_completed_aplicador.html', context)