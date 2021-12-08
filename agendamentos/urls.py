from django.urls import path

from . import views

app_name = 'agendamentos'
urlpatterns = [
    path('', views.index_agenda, name='index_agenda'),
    path('select_timeslot/<int:pk>', views.AgendamentoSelectTimeslotView, name='select_timeslot_agenda'),
    #path('create/', views.AgendamentoCreateView.as_view(), name='create_agenda'),
    path('create/', views.AgendamentoCreateView, name='create_agenda'),
    path('confirmar_vacinacao/', views.VacineiCreateView.as_view(), name='create_vacinei'),
    path('list/', views.AgendamentoListView.as_view(), name='list_agenda'),
    path('delete/<int:pk>', views.AgendamentoDeleteView.as_view(), name='delete_agenda'),
    path('vacinei/list', views.VacineiListView.as_view(), name='list_vacinei'),
]