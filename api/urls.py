from django.urls import path
from .views import *

urlpatterns = [
    path('pacientes/', PacienteList.as_view()),
    path('agendamentos/', AgendamentoList.as_view()),
    path('vacinas/', VacinasList.as_view()),
    path('estoques/', EstoqueList.as_view()),
    path('postos/', PostosDeVacinacaoList.as_view()),
    path('vacineis/', VacineiList.as_view()),
    path('aplicadores/', AplicadorList.as_view()),

    path('pacientes/<int:pk>', PacienteDetail.as_view()),
    path('agendamentos/<int:pk>', AgendamentoDetail.as_view()),
    path('vacinas/<int:pk>', VacinasDetail.as_view()),
    path('estoques/<int:pk>', EstoqueDetail.as_view()),
    path('postos/<int:pk>', PostosDeVacinacaoDetail.as_view()),
    path('vacineis/<int:pk>', VacineiDetail.as_view()),
    path('aplicadores/<int:pk>', AplicadorDetail.as_view()),
]