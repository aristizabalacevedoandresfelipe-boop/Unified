from rest_framework.routers import DefaultRouter
from .views import CarreraViewSet

router = DefaultRouter()
router.register('carreras', CarreraViewSet)

urlpatterns = router.urls