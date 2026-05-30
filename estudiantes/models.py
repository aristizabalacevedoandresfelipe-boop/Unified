from django.db import models

class Estudiante(models.Model):
    nombre   = models.CharField(max_length=100)
    correo   = models.EmailField()
    cedula   = models.CharField(max_length=20, blank=True)
    carrera  = models.CharField(max_length=200, blank=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre