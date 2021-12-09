from django.urls import path

from . import views
app_name = 'accounts'
urlpatterns = [
    path('signup/', views.signup_paciente, name='signup'),
    path('signup_aplicador/', views.signup_aplicador, name='signup_aplicador'),
    path('update_paciente/', views.completa_cadastro_paciente, name='update_paciente'),
    path('update_aplicador/', views.completa_cadastro_aplicador, name='update_aplicador'),
    path('update_completo/', views.cadastro_completo, name='update_completo'),
    path('update_completo_aplicador/', views.cadastro_completo_aplicador, name='update_completo_aplicador'),
]