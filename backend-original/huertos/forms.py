from django import forms
from .models import Responsable, Huerto, Cultivo, Cuidado, Cosecha

class DateInput(forms.DateInput):
    input_type = "date"

class ResponsableForm(forms.ModelForm):
    class Meta:
        model = Responsable
        fields = ["nombre", "apellido", "correo"]

class HuertoForm(forms.ModelForm):
    class Meta:
        model = Huerto
        fields = ["nombre", "ubicacion", "tamano", "responsable"]

class CultivoForm(forms.ModelForm):
    class Meta:
        model = Cultivo
        fields = ["nombre", "tipo", "fecha_siembra", "estado", "huerto"]
        widgets = {"fecha_siembra": DateInput()}

class CuidadoForm(forms.ModelForm):
    class Meta:
        model = Cuidado
        fields = ["descripcion", "fecha", "cultivo"]
        widgets = {"fecha": DateInput()}

class CosechaForm(forms.ModelForm):
    class Meta:
        model = Cosecha
        fields = ["fecha", "cantidad", "unidad", "cultivo"]
        widgets = {"fecha": DateInput()}
