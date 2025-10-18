# Django — Tablero de Mensajes

Proyecto Django minimal: un tablero de mensajes para propósitos de desarrollo y pruebas.

## Descripción

Este repositorio contiene una aplicación Django sencilla para publicar y ver mensajes. El README incluye pasos rápidos para poner el proyecto en marcha en Windows (PowerShell).

## Requisitos

- Python 3.8+ instalado en el sistema
- Git (opcional)
- Archivo de dependencias: `requeriments.txt` (nota: el nombre está en español con una sola 'r')

## Preparación (PowerShell)

1. Crear y activar un entorno virtual (recomendado):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la ejecución de scripts, permite la política para el usuario actual (ejecutar como usuario):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
```

2. Instalar dependencias:

```powershell
pip install --upgrade pip
pip install -r requeriments.txt
```

3. Ejecutar migraciones y crear un superusuario:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Levantar el servidor de desarrollo:

```powershell
python manage.py runserver
```

Accede a http://127.0.0.1:8000/ en tu navegador.

## Comandos útiles

- Ejecutar en otro puerto: `python manage.py runserver 0.0.0.0:8080`
- Recolectar archivos estáticos (producción): `python manage.py collectstatic --noinput`
- Correr pruebas (si existen): `python manage.py test`

## Estructura básica del proyecto

- `manage.py` — Utilidad de Django para tareas administrativas
- `django_project/` — Configuración del proyecto (settings, urls, wsgi, asgi)
- `requeriments.txt` — Dependencias del proyecto (pip)

## Notas

- El archivo de dependencias se llama `requeriments.txt`. Si prefieres `requirements.txt`, renómbralo y actualiza cualquier documentación o script.
- Para despliegue en producción revisa `django_project/settings.py` y configura las variables de entorno (SECRET_KEY, DEBUG=False, ALLOWED_HOSTS, base de datos, etc.).

Si quieres, puedo añadir una sección de despliegue paso a paso (Gunicorn + Nginx) o un archivo `.env` de ejemplo.

