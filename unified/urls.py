from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from estudiantes.views import EstudianteViewSet
from profesores.views import ProfesorViewSet
from carreras.views import CarreraViewSet
from materias.views import MateriaViewSet

router = routers.DefaultRouter()
router.register(r'estudiantes', EstudianteViewSet)
router.register(r'profesores',  ProfesorViewSet)
router.register(r'carreras',    CarreraViewSet)
router.register(r'materias',    MateriaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/',   include(router.urls)),
]