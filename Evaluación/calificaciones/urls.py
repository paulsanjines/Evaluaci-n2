from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_calificaciones, name='listar_calificaciones'),
    path('registro/', views.registrar_calificacion, name='registrar_calificacion'),
    
    path('nuevo-estudiante/', views.crear_estudiante, name='crear_estudiante'),
]