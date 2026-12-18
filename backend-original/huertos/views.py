from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView
from .models import Responsable, Huerto, Cultivo, Cuidado, Cosecha
from .forms import ResponsableForm, HuertoForm, CultivoForm, CuidadoForm, CosechaForm


class InicioView(TemplateView):
    template_name = "huertos/inicio.html"


class ResponsableLista(ListView):
    model = Responsable
    template_name = "huertos/lista.html"
    context_object_name = "objetos"
    extra_context = {"titulo": "Responsables", "crear_url": "responsable-nuevo"}

class ResponsableCrear(CreateView):
    model = Responsable
    form_class = ResponsableForm
    template_name = "huertos/formulario.html"
    success_url = reverse_lazy("responsables")
    extra_context = {"titulo": "Nuevo responsable"}

class HuertoLista(ListView):
    model = Huerto
    template_name = "huertos/lista.html"
    context_object_name = "objetos"
    extra_context = {"titulo": "Huertos", "crear_url": "huerto-nuevo"}

class HuertoCrear(CreateView):
    model = Huerto
    form_class = HuertoForm
    template_name = "huertos/formulario.html"
    success_url = reverse_lazy("huertos")
    extra_context = {"titulo": "Nuevo huerto"}

class CultivoLista(ListView):
    model = Cultivo
    template_name = "huertos/lista.html"
    context_object_name = "objetos"
    extra_context = {"titulo": "Cultivos", "crear_url": "cultivo-nuevo"}

class CultivoCrear(CreateView):
    model = Cultivo
    form_class = CultivoForm
    template_name = "huertos/formulario.html"
    success_url = reverse_lazy("cultivos")
    extra_context = {"titulo": "Nuevo cultivo"}

class CuidadoLista(ListView):
    model = Cuidado
    template_name = "huertos/lista.html"
    context_object_name = "objetos"
    extra_context = {"titulo": "Cuidados", "crear_url": "cuidado-nuevo"}

class CuidadoCrear(CreateView):
    model = Cuidado
    form_class = CuidadoForm
    template_name = "huertos/formulario.html"
    success_url = reverse_lazy("cuidados")
    extra_context = {"titulo": "Nuevo cuidado"}

class CosechaLista(ListView):
    model = Cosecha
    template_name = "huertos/lista.html"
    context_object_name = "objetos"
    extra_context = {"titulo": "Cosechas", "crear_url": "cosecha-nuevo"}

class CosechaCrear(CreateView):
    model = Cosecha
    form_class = CosechaForm
    template_name = "huertos/formulario.html"
    success_url = reverse_lazy("cosechas")
    extra_context = {"titulo": "Nueva cosecha"}
