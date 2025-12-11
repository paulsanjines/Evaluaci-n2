from django.shortcuts import render, redirect
from .models import RegistroCalificacion
# AQUÍ ESTABA EL ERROR: Antes importabas UserCreationForm. 
# AHORA importamos EstudianteForm desde nuestro archivo .forms
from .forms import CalificacionForm, EstudianteForm 

# 1. Listado (Igual que antes)
def listar_calificaciones(request):
    calificaciones = RegistroCalificacion.objects.all()
    return render(request, 'calificaciones/lista.html', {'calificaciones': calificaciones})

# 2. Registrar Nota (Igual que antes)
def registrar_calificacion(request):
    if request.method == 'POST':
        form = CalificacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_calificaciones')
    else:
        form = CalificacionForm()
    return render(request, 'calificaciones/registro.html', {'form': form})

# 3. Crear Estudiante (CORREGIDO)
def crear_estudiante(request):
    if request.method == 'POST':
        # USAMOS EstudianteForm (Nombre, Cedula...), NO UserCreationForm (Password)
        form = EstudianteForm(request.POST) 
        if form.is_valid():
            form.save()
            # Al guardar, volvemos a la pantalla de calificar
            return redirect('registrar_calificacion')
    else:
        # Mostramos el formulario vacío de Estudiante
        form = EstudianteForm()
    
    return render(request, 'calificaciones/nuevo_estudiante.html', {'form': form})