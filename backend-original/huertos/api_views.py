from rest_framework import generics
from .models import Responsable, Huerto, Cultivo, Cuidado, Cosecha
from .serializers import (
    ResponsableSerializer, HuertoSerializer, CultivoSerializer,
    CuidadoSerializer, CosechaSerializer,
)


class ResponsableListaCrear(generics.ListCreateAPIView):
    queryset = Responsable.objects.all()
    serializer_class = ResponsableSerializer


class ResponsableLista(generics.ListAPIView):
    queryset = Responsable.objects.all()
    serializer_class = ResponsableSerializer


class HuertoListaCrear(generics.ListCreateAPIView):
    queryset = Huerto.objects.select_related("responsable").all()
    serializer_class = HuertoSerializer


class HuertoLista(generics.ListAPIView):
    queryset = Huerto.objects.select_related("responsable").all()
    serializer_class = HuertoSerializer


class CultivoListaCrear(generics.ListCreateAPIView):
    queryset = Cultivo.objects.select_related("huerto").all()
    serializer_class = CultivoSerializer


class CultivoLista(generics.ListAPIView):
    queryset = Cultivo.objects.select_related("huerto").all()
    serializer_class = CultivoSerializer


class CuidadoListaCrear(generics.ListCreateAPIView):
    queryset = Cuidado.objects.select_related("cultivo").all()
    serializer_class = CuidadoSerializer


class CosechaListaCrear(generics.ListCreateAPIView):
    queryset = Cosecha.objects.select_related("cultivo").all()
    serializer_class = CosechaSerializer
