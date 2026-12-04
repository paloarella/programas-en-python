from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import ProductoViewSet

router=DefaultRouter() #conecta el router directamente a la raíz de la app
router.register(r'productos', ProductoViewSet, basename='producto')

urlpatterns=[
    path('', include(router.urls)),
]
