from django.urls import path
from . import views
from . import api_views

urlpatterns = [
    path("", views.InicioView.as_view(), name="inicio"),
    path("responsables/", views.ResponsableLista.as_view(), name="responsables"),
    path("responsables/nuevo/", views.ResponsableCrear.as_view(), name="responsable-nuevo"),
    path("huertos/", views.HuertoLista.as_view(), name="huertos"),
    path("huertos/nuevo/", views.HuertoCrear.as_view(), name="huerto-nuevo"),
    path("cultivos/", views.CultivoLista.as_view(), name="cultivos"),
    path("cultivos/nuevo/", views.CultivoCrear.as_view(), name="cultivo-nuevo"),
    path("cuidados/", views.CuidadoLista.as_view(), name="cuidados"),
    path("cuidados/nuevo/", views.CuidadoCrear.as_view(), name="cuidado-nuevo"),
    path("cosechas/", views.CosechaLista.as_view(), name="cosechas"),
    path("cosechas/nuevo/", views.CosechaCrear.as_view(), name="cosecha-nuevo"),

    path("api/", __import__("django.urls", fromlist=["include"]).include([
        path("responsables/", api_views.ResponsableListaCrear.as_view(), name="api-responsables"),
        path("responsables/solo-lectura/", api_views.ResponsableLista.as_view(), name="api-responsables-lectura"),
        path("huertos/", api_views.HuertoListaCrear.as_view(), name="api-huertos"),
        path("huertos/solo-lectura/", api_views.HuertoLista.as_view(), name="api-huertos-lectura"),
        path("cultivos/", api_views.CultivoListaCrear.as_view(), name="api-cultivos"),
        path("cultivos/solo-lectura/", api_views.CultivoLista.as_view(), name="api-cultivos-lectura"),
        path("cuidados/", api_views.CuidadoListaCrear.as_view(), name="api-cuidados"),
        path("cosechas/", api_views.CosechaListaCrear.as_view(), name="api-cosechas"),
    ])),
]
