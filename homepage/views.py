from django.shortcuts import render

def homepage(request):
    context = {}
    return render(request, 'homepage/homepage.html', context)

def about(request):
    context = {}
    return render(request, 'homepage/about.html', context)