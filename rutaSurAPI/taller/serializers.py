import re
from rest_framework import serializers
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"

    def validate_rut(self, value):
        rut = value.strip().upper().replace(".", "").replace(" ", "")
        if "-" not in rut and len(rut) >= 2:
            rut = f"{rut[:-1]}-{rut[-1]}"
        if not re.match(r"^\d{7,8}-[\dK]$", rut):
            raise serializers.ValidationError(
                "El RUT debe ir sin espacios y con guion verificador (ej: 12345678-5)."
            )
        return rut


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = "__all__"


class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source="propietario.nombre", read_only=True)
    propietario_rut = serializers.CharField(source="propietario.rut", read_only=True)

    class Meta:
        model = Vehiculo
        fields = "__all__"

    def validate_patente(self, value):
        patente = value.strip().upper().replace(" ", "").replace("-", "")
        if len(patente) < 6 or not re.match(r"^[A-Z0-9]+$", patente):
            raise serializers.ValidationError(
                "La patente debe tener al menos 6 caracteres alfanuméricos."
            )
        return patente

    def validate_anio(self, value):
        if not (1960 <= value <= 2027):
            raise serializers.ValidationError("El año debe estar entre 1960 y 2027.")
        return value


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source="vehiculo.patente", read_only=True)
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = "__all__"

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError("El costo_total debe ser mayor a 0.")
        return value

    def validate(self, attrs):
        inst = self.instance
        categoria = attrs.get("categoria", getattr(inst, "categoria", None))
        estado = attrs.get("estado", getattr(inst, "estado", "INGRESADA"))
        diagnostico = attrs.get("diagnostico", getattr(inst, "diagnostico", "")) or ""

        if categoria and not categoria.activa:
            raise serializers.ValidationError({
                "categoria": "No se puede crear ni actualizar una orden con una categoría inactiva."
            })

        if estado == "FINALIZADA" and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                "diagnostico": "Para finalizar la orden, el diagnóstico debe tener al menos 15 caracteres."
            })

        return attrs
