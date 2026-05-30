from django.db import models

class Materia(models.Model):
    nombre   = models.CharField(max_length=100)
    creditos = models.IntegerField(default=3)
    carrera  = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.nombre