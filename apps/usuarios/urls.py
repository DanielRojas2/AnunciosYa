from django.urls import path
from rest_framework.routers import DefaultRouter
from .views.DepartamentosViewSet import DepartamentosViewSet

router = DefaultRouter()

router.register(r'departamentos', DepartamentosViewSet, basename='departamentos')

urlpatterns = router.urls
