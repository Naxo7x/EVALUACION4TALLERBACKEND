from django.urls import path
from .views import (
    ClienteListCreateView,
    ClienteDetailView,
    CategoriaServicioListCreateView,
    CategoriaServicioDetailView,
    VehiculoListCreateView,
    VehiculoDetailView,
    OrdenTrabajoListCreateView,
    OrdenTrabajoDetailView,
)

urlpatterns = [
    path("clientes/", ClienteListCreateView.as_view()),
    path("clientes/<int:pk>/", ClienteDetailView.as_view()),
    path("categorias/", CategoriaServicioListCreateView.as_view()),
    path("categorias/<int:pk>/", CategoriaServicioDetailView.as_view()),
    path("vehiculos/", VehiculoListCreateView.as_view()),
    path("vehiculos/<int:pk>/", VehiculoDetailView.as_view()),
    path("ordenes/", OrdenTrabajoListCreateView.as_view()),
    path("ordenes/<int:pk>/", OrdenTrabajoDetailView.as_view()),
]
