from rest_framework import generics
from agendamentos.models import *
from .serializers import *
# Create your views here.

## Lists
class PacienteList(generics.ListAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer

class AgendamentoList(generics.ListAPIView):
    queryset = Agendamento.objects.all()
    serializer_class = AgendamentoSerializer

class VacinasList(generics.ListAPIView):
    queryset = Vacinas.objects.all()
    serializer_class = VacinasSerializer

class EstoqueList(generics.ListAPIView):
    queryset = Estoque.objects.all()
    serializer_class = EstoqueSerializer

class PostosDeVacinacaoList(generics.ListAPIView):
    queryset = PostosDeVacinacao.objects.all()
    serializer_class = PostosDeVacinacaoSerializer

class VacineiList(generics.ListAPIView):
    queryset = Vacinei.objects.all()
    serializer_class = VacineiSerializer

class AplicadorList(generics.ListAPIView):
    queryset = Aplicador.objects.all()
    serializer_class = AplicadorSerializer


#############################################
## Details
class PacienteDetail(generics.RetrieveAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer

class AgendamentoDetail(generics.RetrieveAPIView):
    queryset = Agendamento.objects.all()
    serializer_class = AgendamentoSerializer

class VacinasDetail(generics.RetrieveAPIView):
    queryset = Vacinas.objects.all()
    serializer_class = VacinasSerializer

class EstoqueDetail(generics.RetrieveAPIView):
    queryset = Estoque.objects.all()
    serializer_class = EstoqueSerializer

class PostosDeVacinacaoDetail(generics.RetrieveAPIView):
    queryset = PostosDeVacinacao.objects.all()
    serializer_class = PostosDeVacinacaoSerializer

class VacineiDetail(generics.RetrieveAPIView):
    queryset = Vacinei.objects.all()
    serializer_class = VacineiSerializer

class AplicadorDetail(generics.RetrieveAPIView):
    queryset = Aplicador.objects.all()
    serializer_class = AplicadorSerializer