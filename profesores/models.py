from django.db import models

class Profesor(models.Model):
    nombre       = models.CharField(max_length=100)
    correo       = models.EmailField()
    especialidad = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nombre