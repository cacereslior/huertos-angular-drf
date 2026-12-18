from rest_framework import serializers
from .models import Responsable, Huerto, Cultivo, Cuidado, Cosecha


class ResponsableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Responsable
        fields = ["id", "nombre", "apellido", "correo"]


class HuertoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Huerto
        fields = ["id", "nombre", "ubicacion", "tamano", "responsable"]


class CultivoSerializer(serializers.ModelSerializer):
    huerto_detalle = HuertoSerializer(source='huerto', read_only=True)

    class Meta:
        model = Cultivo
        fields = ["id", "nombre", "tipo", "fecha_siembra", "estado", "huerto", "huerto_detalle"]


class CuidadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cuidado
        fields = ["id", "descripcion", "fecha", "cultivo"]


class CosechaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cosecha
        fields = ["id", "fecha", "cantidad", "unidad", "cultivo"]
