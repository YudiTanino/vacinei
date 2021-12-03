from django.urls import path

from . import views

app_name = 'agendamentos'
urlpatterns = [
    path('', views.index_agenda, name='index_agenda'),
    path('create/', views.AgendamentoCreateView.as_view(), name='create_agenda'),
    path('confirmar_vacinacao/', views.VacineiCreateView.as_view(), name='create_vacinei'),
]