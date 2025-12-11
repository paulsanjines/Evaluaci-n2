from django.db import models

# 1. Creamos el nuevo modelo para el Estudiante (Sin contraseña)
class Estudiante(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    cedula = models.CharField(max_length=10, unique=True)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.nombre} {self.apellido} (C.I: {self.cedula})"

# 2. Actualizamos el modelo de Calificaciones
class RegistroCalificacion(models.Model):
    Asignatura = models.CharField(max_length=100)
    Nota_Obtenida = models.DecimalField(max_digits=4, decimal_places=2)
    Fecha_Evaluacion = models.DateTimeField()
    
    # AHORA apuntamos a nuestro modelo Estudiante, no a User
    Estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.Asignatura} - {self.Estudiante}"