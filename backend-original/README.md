# Sistema de Gestión de Huertos Escolares + Django REST Framework

Proyecto didáctico funcional con Django, SQLite y Django REST Framework. Incluye páginas web de listado/creación, panel de administración y API navegable con operaciones GET y POST.

## 1. Instalar en Windows (PowerShell)

Abre PowerShell dentro de la carpeta que contiene `manage.py` y ejecuta:

```powershell
py -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations huertos
python manage.py migrate
python manage.py runserver
```

Abre http://127.0.0.1:8000/

Si ya tienes un entorno virtual activo, actívalo y ejecuta desde ese entorno `pip install -r requirements.txt`.

## 2. Rutas web

- `/` Inicio
- `/responsables/` y `/responsables/nuevo/`
- `/huertos/` y `/huertos/nuevo/`
- `/cultivos/` y `/cultivos/nuevo/`
- `/cuidados/` y `/cuidados/nuevo/`
- `/cosechas/` y `/cosechas/nuevo/`
- `/admin/` Administración de Django

## 3. Endpoints API

Todos los endpoints con `ListaCrear` permiten GET (consultar) y POST (crear). DRF muestra un formulario en el navegador.

- `GET/POST /api/responsables/`
- `GET/POST /api/huertos/`
- `GET/POST /api/cultivos/`
- `GET/POST /api/cuidados/`
- `GET/POST /api/cosechas/`
- Solo lectura: `/api/responsables/solo-lectura/`, `/api/huertos/solo-lectura/`, `/api/cultivos/solo-lectura/`

## 4. Ejemplo POST para crear un cultivo

Primero crea un responsable en `/api/responsables/`, luego un huerto en `/api/huertos/` usando el ID del responsable. Después, crea un cultivo:

```json
{
  "nombre": "Lechuga",
  "tipo": "Hortaliza",
  "fecha_siembra": "2026-10-12",
  "estado": "sembrado",
  "huerto": 1
}
```

Los campos `responsable` y `huerto` son claves foráneas: envía el ID numérico que exista en la base de datos. Las fechas usan `AAAA-MM-DD`.

## 5. Probar el serializer en la consola

```powershell
python manage.py shell
```

```python
from huertos.models import Cultivo
from huertos.serializers import CultivoSerializer
cultivo = Cultivo.objects.first()
CultivoSerializer(cultivo).data
```

Si la base está vacía, `cultivo` será `None`; crea primero un cultivo desde la web o la API.

## 6. Crear usuario administrador

```powershell
python manage.py createsuperuser
```

Sigue las instrucciones y luego entra a `/admin/`.

## Notas

- La base de datos `db.sqlite3` se crea al ejecutar las migraciones.
- Este proyecto es una base de práctica local. Antes de publicarlo en Internet, cambia `SECRET_KEY`, configura `DEBUG=False`, hosts, permisos y seguridad.
- Si tu proyecto original ya tiene modelos con otros campos, adapta los serializers a los campos reales. Este ZIP es un proyecto independiente listo para probar.
