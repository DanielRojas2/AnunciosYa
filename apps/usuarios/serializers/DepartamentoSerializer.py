from rest_framework import serializers
from ..models.Departamentos import Departamentos

class DepartamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departamentos
        fields = [
            'id',
            'departamento'
        ]
