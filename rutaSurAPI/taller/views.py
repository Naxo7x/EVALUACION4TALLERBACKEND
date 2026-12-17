from django.db.models.deletion import ProtectedError
from rest_framework import generics, mixins, status
from rest_framework.response import Response
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from .serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer,
)


class BaseListCreateView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class BaseDetailView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    protected_msg = "No se puede eliminar porque tiene registros asociados."

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        try:
            return self.destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detail": self.protected_msg}, status=status.HTTP_409_CONFLICT)


# --- CLIENTES ---
class ClienteListCreateView(BaseListCreateView):
    queryset = Cliente.objects.all().order_by("id")
    serializer_class = ClienteSerializer


class ClienteDetailView(BaseDetailView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    protected_msg = "No se puede eliminar el cliente porque tiene registros asociados."


# --- CATEGORIAS ---
class CategoriaServicioListCreateView(BaseListCreateView):
    serializer_class = CategoriaServicioSerializer

    def get_queryset(self):
        qs = CategoriaServicio.objects.all().order_by("id")
        activa = self.request.query_params.get("activa")
        if activa is not None:
            val = activa.strip().lower()
            if val in ("true", "1"):
                qs = qs.filter(activa=True)
            elif val in ("false", "0"):
                qs = qs.filter(activa=False)
        return qs


class CategoriaServicioDetailView(BaseDetailView):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer
    protected_msg = "No se puede eliminar la categoría porque tiene órdenes asociadas."


# --- VEHICULOS ---
class VehiculoListCreateView(BaseListCreateView):
    queryset = Vehiculo.objects.select_related("propietario").all().order_by("id")
    serializer_class = VehiculoSerializer


class VehiculoDetailView(BaseDetailView):
    queryset = Vehiculo.objects.select_related("propietario").all()
    serializer_class = VehiculoSerializer
    protected_msg = "No se puede eliminar el vehículo porque tiene órdenes asociadas."


# --- ORDENES DE TRABAJO ---
class OrdenTrabajoListCreateView(BaseListCreateView):
    queryset = OrdenTrabajo.objects.select_related("vehiculo", "categoria").all().order_by("-fecha_creacion")
    serializer_class = OrdenTrabajoSerializer


class OrdenTrabajoDetailView(BaseDetailView):
    queryset = OrdenTrabajo.objects.select_related("vehiculo", "categoria").all()
    serializer_class = OrdenTrabajoSerializer
    protected_msg = "No se puede eliminar la orden porque tiene registros asociados."
