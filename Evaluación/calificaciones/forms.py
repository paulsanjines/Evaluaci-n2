from django import forms
from .models import RegistroCalificacion, Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'apellido', 'cedula', 'telefono'] # Solo los datos que pediste
        labels = {
            'cedula': 'Cédula de Identidad',
            'telefono': 'Número de Teléfono'
        }

class CalificacionForm(forms.ModelForm):
    class Meta:
        model = RegistroCalificacion
        fields = ['Asignatura', 'Nota_Obtenida', 'Fecha_Evaluacion', 'Estudiante']
        widgets = {
            'Fecha_Evaluacion': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'Estudiante': 'Seleccionar Estudiante',
        }