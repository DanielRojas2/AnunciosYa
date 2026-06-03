from rest_framework import viewsets
from ..models.Departamentos import Departamentos
from ..serializers.DepartamentoSerializer import DepartamentoSerializer

class DepartamentosViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Departamentos.objects.all()
    serializer_class = DepartamentoSerializer
