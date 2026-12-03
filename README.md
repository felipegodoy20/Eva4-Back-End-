<<<<<<< HEAD
# Nombre Felipe Godoy Ponce
=======
# Nombre: Felipe Godoy Ponce
>>>>>>> a47a35fdaa7df412167c78d08b95dada61db71a9
# Evaluación 4 Back End - Sección:N4-P1-C1 - API RESTful con Django REST Framework y JWT

API para gestionar la entidad **Empleado**, con admin en español, autenticación JWT,
permisos por grupo, un CRUD con templates de Django y un front end HTML que consume la API.

## Instalación
```bash
git clone https://github.com/felipegodoy20/Eva4-Back-End-.git
cd Eva4-Back-End-
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux:      source .venv/bin/activate
pip install -r requirements.txt
```

Copiar `.env.example` a `.env` y completar con los datos de la base de datos MySQL.

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Rutas
| Ruta | Descripción |
|---|---|
| `/` | Front end con login JWT (listar, agregar, eliminar vía API) |
| `/web/` | CRUD con templates de Django (requiere login) |
| `/web/agregar/` | Formulario para crear un trabajador |
| `/admin/` | Panel de administración en español |
| `/api-auth/login/` | Login de sesión para las vistas `/web/` |
| `/api/token/` | POST: obtiene los tokens `access` y `refresh` |
| `/api/token/refresh/` | POST: renueva el `access` |
| `/api/trabajadores/` | GET lista, POST crea |
| `/api/trabajadores/<id>/` | GET, PUT, PATCH, DELETE |

Las rutas de la API requieren el encabezado `Authorization: Bearer <access>`.

## Usuarios de prueba
- `admin`: superusuario, acceso total.
- `consulta`: grupo `Consultores`, solo puede consultar. Crear, editar o borrar responde 403.
