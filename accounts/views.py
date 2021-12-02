from django.shortcuts import render
from django.views import generic
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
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
            user_group = Group.objects.get(name='paciente')
            user.groups.add(user_group)

            return HttpResponseRedirect('../../')
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)

def signup_aplicador(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_group = Group.objects.get(name='aplicador')
            user.groups.add(user_group)
            
            return HttpResponseRedirect('../../')
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)