from django.urls import path

from . import views

app_name = 'agendamentos'
urlpatterns = [
    path('', views.index_agenda, name='index_agenda'),
    path('create/', views.AgendamentoCreateView, name='create_agenda'),
    path('select_posto/<int:pk>', views.AgendamentoSelectPosto, name='select_posto'),
    path('select_timeslot/<int:pk>', views.AgendamentoSelectTimeslotView, name='select_timeslot_agenda'),
    #path('create/', views.AgendamentoCreateView.as_view(), name='create_agenda'),
    
    path('vacinas/list/', views.VacinaListView.as_view(), name='list_vacina'),
    path('list/', views.AgendamentoListView.as_view(), name='list_agenda'),
    path('delete/<int:pk>', views.AgendamentoDeleteView.as_view(), name='delete_agenda'),
    path('vacinei/list', views.VacineiListView.as_view(), name='list_vacinei'),

    path('homepage_aplicador/', views.homepage_aplicador, name='homepage_aplicador'),
    path('list_aplicador/', views.list_aplicador, name='list_aplicador'),
    path('vacinas_agendadas/', views.AplicadorListView.as_view(), name='vacinas_agendadas'),
    path('delete_aplicador/<int:pk>', views.AplicadorDeleteView.as_view(), name='delete_aplicador'),
    path('confirmar_vacinacao/<int:pk>', views.VacineiCreateView3, name='create_vacinei'),
    path('aplicador_vacinei/list', views.AplicadorVacineiListView.as_view(), name='list_aplicador_vacinei'),
    path('estoque/', views.EstoqueListView.as_view(), name='list_estoque'),
]