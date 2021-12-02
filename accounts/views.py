from django.shortcuts import render
from django.views import generic
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = '../../' #reverse_lazy('login')
    template_name = 'accounts/signup.html'

def signup(request):
    if request.method == 'Post':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            print('teste')
            form.save()
            return HttpResponseRedirect(reverse('index'))
    else:
        form = UserCreationForm()
    
    context = {'form': form}
    return render(request, 'accounts/signup.html', context)