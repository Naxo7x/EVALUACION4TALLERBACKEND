# Desarrollo con Inteligencia Artificial — RutaSur Fleet & Service API (`rutaSurAPI`)

## 1. Contexto del apoyo con IA
Durante el desarrollo de la **Evaluación Sumativa 4 (ES4)** para el caso **RutaSur Fleet & Service**, se utilizó asistencia de Inteligencia Artificial como apoyo puntual en tareas de organización, revisión y documentación del proyecto (`rutaSurAPI` y app `taller`).

El uso de IA fue un apoyo complementario y no reemplazó el trabajo propio ni la verificación directa del código, la base de datos y las pruebas en el entorno local.

---

## 2. Apoyo en estructura, modelos y respuestas JSON
La IA se empleó para orientar y revisar puntos concretos de la arquitectura del proyecto:
- **Configuración de DRF:** Revisión del registro de `rest_framework` en `INSTALLED_APPS` y ajustes básicos de configuración en `settings.py`.
- **Modelos y relaciones:** Apoyo para ordenar las entidades (`Cliente`, `CategoriaServicio`, `Vehiculo` y `OrdenTrabajo`) con sus relaciones `ForeignKey` y reglas de borrado (`CASCADE` y `PROTECT`).
- **Formato JSON y códigos de estado:** Verificación de respuestas en formato JSON (`Content-Type: application/json`) y uso de códigos HTTP como `200`, `201`, `400` y `404` según el resultado de cada operación.

---

## 3. Apoyo en validaciones y vistas
Con apoyo de la IA se revisaron y ajustaron algunas validaciones y vistas:
- **Validaciones en serializers:** Apoyo para estructurar validaciones de campo y de objeto (formato y normalización de RUT en `Cliente`, rango de año `1960–2027` y normalización de patente en `Vehiculo`, y reglas de `costo_total > 0`, categoría activa y diagnóstico mínimo de 15 caracteres al cerrar en `FINALIZADA` en `OrdenTrabajo`).
- **Vistas y endpoints:** Apoyo para depurar vistas basadas en `GenericAPIView` y mixins, resolver importaciones y mantener el filtro por estado activo en categorías.

---

## 4. Buenas prácticas de configuración y manejo de errores (sin JWT)
En esta versión de la API **no se implementó autenticación JWT**; el apoyo de IA en el ámbito de seguridad y estabilidad se limitó a recomendaciones prácticas:
- **Variables de entorno:** Separar datos sensibles en `.env` (excluido del repositorio) y dejar `.env.example` como referencia sin credenciales reales ni `SECRET_KEY` en texto plano.
- **Manejo de errores:** Capturar excepciones como `ProtectedError` al eliminar registros asociados para responder con un mensaje controlado en JSON en vez de un error de servidor sin tratar.

---

## 5. Pruebas, documentación y revisión manual
La IA también ayudó a redactar borradores de documentación y a ordenar casos de prueba en **Thunder Client**:
- **Pruebas y datos:** Apoyo para organizar peticiones CRUD (`200`/`201`), pruebas de validación (`400`) y consultas inexistentes (`404`), junto con la carga de datos de prueba y el respaldo `.sql`.
- **Revisión humana:** Cada cambio se probó directamente con el servidor local de Django, la base de datos y Thunder Client, corrigiendo errores de importación, rutas y entorno encontrados durante el proceso.
