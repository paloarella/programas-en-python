from django.urls import path
from .views import HomeView, ClienteCreateView, ClienteDetailView, ClienteDeleteView, ClienteUpdateView

app_name='core'

urlpatterns=[
    path('', HomeView.as_view(),name="home"),
    path('clientes/create', ClienteCreateView.as_view(), name="cliente_create"),
    path('clientes/<int:pk>/', ClienteDetailView.as_view(), name="cliente_detail"),
    path('clientes/delete/<int:pk>', ClienteDeleteView.as_view(), name="cliente_delete"),
    path('clientes/update/<int:pk>', ClienteUpdateView.as_view(), name="cliente_update"), #listas basadas en clase
]
