from django.contrib import admin
from .models import RegistroCalificacion

# Esto hace visible la tabla en el panel de administración
admin.site.register(RegistroCalificacion)