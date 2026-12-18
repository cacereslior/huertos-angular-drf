# Gestión de huertos escolares

Demostración individual de Angular con Django REST Framework, integrada con el proyecto existente django_rest_framework_huertos del archivo local. Usa registros ficticios y una base SQLite local. El backend de práctica admite escrituras locales sin inicio de sesión y no está preparado para publicarse.

## Ejecutar el backend

Desde la carpeta del proyecto, ejecuta:

```text
python -m pip install -r backend-original/requirements.txt
python backend-original/manage.py migrate
python backend-original/manage.py loaddata demo
python backend-original/manage.py runserver 127.0.0.1:8001
```

## Ejecutar Angular

Con Node.js 22.12 o superior compatible, abre otra terminal en la misma carpeta:

```text
npm ci
npm start
```

Abre http://localhost:4200. La API autoriza exactamente ese origen. El listado muestra la huerto anidado y conserva la clave foránea numérica para POST. Consulta http://127.0.0.1:8001/api/cultivos/ desde el navegador para ver la API navegable.


## Evidencia de funcionamiento

![Página Angular consumiendo la API](evidencia/angular-captura.png)

Las respuestas de prueba están en [resultados-api.json](evidencia/resultados-api.json).
