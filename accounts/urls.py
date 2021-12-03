from django.urls import path

from . import views

urlpatterns = [
    path('signup/', views.signup_paciente, name='signup'),
    path('signup_aplicador/', views.signup_aplicador, name='signup_aplicador'),
]