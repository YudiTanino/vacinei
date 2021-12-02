from django.shortcuts import render

def homepage(request):
    context = {}
    return render(request, 'homepage/homepage.html', context)

def about(request):
    context = {}
    return render(request, 'homepage/about.html', context)

def cadastro(request):
    context = {}
    return render(request, 'homepage/cadastro.html', context)

def login(request):
    context = {}
    return render(request, 'homepage/login.html', context)