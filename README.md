# RutaSur Fleet & Service API (`rutaSurAPI`)

API RESTful desarrollada con **Django** y **Django REST Framework (DRF)** para la gestión de **Clientes**, **Categorías de Servicio**, **Vehículos** y **Órdenes de Trabajo** del caso **RutaSur Fleet & Service**, con comunicación en formato **JSON** y respaldo en base de datos relacional (`rutasur_db`).

> **Nota:** Todos los endpoints trabajan en formato JSON con códigos HTTP semánticos (`200`, `201`, `400`, `404`, además de `409` ante `ProtectedError` al eliminar registros protegidos). Esta versión no implementa autenticación JWT.

## Estructura del proyecto (`Es4`)

    Es4/
    ├── BaseDeDatos/            # Respaldo .sql de la base de datos
    ├── rutaSurAPI/             # Proyecto principal de Django
    │   ├── manage.py
    │   ├── rutaSurAPI/         # Configuración (settings.py, urls.py, etc.)
    │   └── taller/             # Aplicación principal
    │       ├── models.py       # Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
    │       ├── serializers.py  # Serializadores y validaciones de campo/objeto
    │       ├── views.py        # Vistas basadas en GenericAPIView y mixins
    │       ├── urls.py         # Rutas bajo /api/
    │       └── migrations/     # Migraciones de la app taller
    ├── THUNDER/                # Colección exportada de Thunder Client (RutaSurapi)
    ├── .env.example            # Plantilla de variables de entorno (sin secretos)
    ├── .gitignore
    ├── DESARROLLO_IA.md        # Registro del apoyo de IA en el desarrollo
    ├── README.md
    └── requirements.txt

## Requisitos previos

- Python 3.10+ y pip
- Entorno virtual (venv)
- Base de datos relacional (MySQL / MariaDB) en ejecución
- Cliente SQL (ej. DBeaver) y cliente HTTP (Thunder Client en VS Code)

## Instalación y ejecución (paso a paso)

1. **Activar el entorno virtual (desde la carpeta `Es4`):**
   `venv\Scripts\activate`
   *(En PowerShell, si bloquea la activación, puedes usar `.\venv\Scripts\Activate.ps1` o `.\venv\Scripts\python.exe` directamente).*

2. **Instalar dependencias:**
   `pip install -r requirements.txt`

3. **Configurar variables de entorno:**
   Copia `.env.example` a `.env` y completa tus datos locales (`SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`). `.env` está ignorado en `.gitignore` y no debe subirse al repositorio.

4. **Preparar base de datos y migraciones:**
   Asegúrate de tener creada la base de datos (`rutasur_db` o el nombre definido en `DB_NAME`) e importa el respaldo `.sql` de `BaseDeDatos/` o ejecuta las migraciones:
   `cd rutaSurAPI`
   `python manage.py makemigrations`
   `python manage.py migrate`

5. **Ejecutar el servidor de desarrollo:**
   `python manage.py runserver`
   La API quedará escuchando en `http://127.0.0.1:8000/api/`.

## Endpoints de la API

URL base local: `http://127.0.0.1:8000/api/`

- **Clientes:**
  - `GET, POST /api/clientes/` — Listar y crear clientes
  - `GET, PUT, PATCH, DELETE /api/clientes/<id>/` — Consultar, actualizar o eliminar cliente por ID
- **Categorías:**
  - `GET, POST /api/categorias/` — Listar (soporta `?activa=true` / `?activa=false`) y crear categorías
  - `GET, PUT, PATCH, DELETE /api/categorias/<id>/` — Consultar, actualizar o eliminar categoría por ID
- **Vehículos:**
  - `GET, POST /api/vehiculos/` — Listar y crear vehículos
  - `GET, PUT, PATCH, DELETE /api/vehiculos/<id>/` — Consultar, actualizar o eliminar vehículo por ID
- **Órdenes:**
  - `GET, POST /api/ordenes/` — Listar y crear órdenes de trabajo
  - `GET, PUT, PATCH, DELETE /api/ordenes/<id>/` — Consultar, actualizar o eliminar orden por ID

Los IDs inexistentes responden `404 Not Found`, los errores de validación `400 Bad Request` en JSON y los intentos de borrar registros con relaciones protegidas responden de forma controlada (`409` en `BaseDetailView` ante `ProtectedError`).

## Ejemplos de payload (JSON)

- **Crear cliente — `POST /api/clientes/`**
  `{ "rut": "19876543-2", "nombre": "Camila Soto", "correo": "camila.soto@gmail.cl", "telefono": "+56977112233" }`

- **Crear categoría — `POST /api/categorias/`**
  `{ "nombre": "Frenos y Suspension", "descripcion": "Revision y reemplazo de pastillas, discos y amortiguadores.", "activa": true }`

- **Crear vehículo — `POST /api/vehiculos/`**
  `{ "patente": "KPLM42", "marca": "Hyundai", "modelo": "Accent", "anio": 2020, "propietario": 2 }`
  - `propietario`: ID de un cliente existente.
  - En las consultas `GET`, se incluyen los datos relacionados junto con información descriptiva de lectura.

- **Crear orden de trabajo — `POST /api/ordenes/`**
  `{ "folio": "OT-2026-0101", "vehiculo": 1, "categoria": 1, "diagnostico": "Revision de frenos delanteros y cambio de pastillas por desgaste.", "costo_total": "85000.00", "estado": "INGRESADA" }`
  - `vehiculo` y `categoria`: IDs existentes.
  - Estados válidos: `INGRESADA`, `EN_REPARACION`, `FINALIZADA`.
  - En las consultas `GET`, se incluye información descriptiva de lectura junto con las relaciones.

## Reglas de validación implementadas

- **Cliente:** `rut` con formato válido (sin espacios y con guion verificador) y normalizado antes de guardar; `rut` y `correo` únicos.
- **Vehículo:** `anio` entre `1960` y `2027`; `patente` normalizada a mayúsculas y con al menos 6 caracteres alfanuméricos.
- **Orden de trabajo:** `costo_total` estrictamente mayor a `0`; no permite crear ni actualizar una orden vinculada a una `CategoriaServicio` con `activa=False` (`400 Bad Request`); no permite registrar ni actualizar una orden en estado `FINALIZADA` si `diagnostico` tiene menos de 15 caracteres (`400 Bad Request`).

## Archivos de entrega

- Código fuente de `rutaSurAPI` y app `taller` (incluyendo carpetas de migraciones).
- `requirements.txt` y `.env.example`.
- Respaldo `.sql` de la base de datos con los datos mínimos precargados.
- Colección exportada de **Thunder Client** con pruebas CRUD (`200`/`201`), errores de validación (`400`) y consultas inexistentes (`404`).
- Registro del apoyo de IA en `DESARROLLO_IA.md` y video demostrativo.
