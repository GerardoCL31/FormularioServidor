@echo off
setlocal

:: === CONFIGURACIÓN ===
set PROYECTO=entrenoproj
set APP=entrenoapp

echo ==========================================
echo 🚀 CREANDO ENTORNO VIRTUAL Y PROYECTO DJANGO
echo ==========================================

:: 1. Crear entorno virtual si no existe
if not exist .venv (
    echo 🔹 Creando entorno virtual...
    python -m venv .venv
)

:: 2. Activar entorno virtual (sin PowerShell)
call .venv\Scripts\activate.bat

:: 3. Instalar Django
echo 🔹 Instalando Django...
pip install django >nul

:: 4. Crear requirements.txt
pip freeze > requirements.txt

:: 5. Crear proyecto Django (si no existe)
if not exist %PROYECTO% (
    echo 🔹 Creando proyecto %PROYECTO%...
    django-admin startproject %PROYECTO% .
)

:: 6. Crear app (si no existe)
if not exist %APP% (
    echo 🔹 Creando app %APP%...
    python manage.py startapp %APP%
)

:: 7. Crear vista "Hola mundo"
echo 🔹 Creando vista Hola Mundo...
(
echo from django.http import HttpResponse
echo.
echo def index(request):
echo     return HttpResponse("¡Hola mundo desde Django!")
) > %APP%\views.py

:: 8. Crear urls.py de la app
echo 🔹 Configurando URLs de la app...
(
echo from django.urls import path
echo from . import views
echo.
echo urlpatterns = [
echo     path('', views.index, name='index'),
echo ]
) > %APP%\urls.py

:: 9. Configurar urls.py del proyecto
echo 🔹 Configurando URLs del proyecto...
(
echo from django.contrib import admin
echo from django.urls import include, path
echo.
echo urlpatterns = [
echo     path('admin/', admin.site.urls),
echo     path('', include('%APP%.urls')),
echo ]
) > %PROYECTO%\urls.py

:: 10. Añadir la app al settings.py
echo 🔹 Añadiendo la app a settings.py...
powershell -Command ^
    "$content = Get-Content '%PROYECTO%\settings.py';" ^
    "$line = '    ''%APP%'',';" ^
    "if ($content -notmatch [regex]::Escape($line)) {" ^
    "    $content = $content -replace 'INSTALLED_APPS = \[', 'INSTALLED_APPS = [`n'+$line';';" ^
    "    $content | Set-Content '%PROYECTO%\settings.py';" ^
    "}"

:: 11. Aplicar migraciones
echo 🔹 Aplicando migraciones...
python manage.py migrate >nul

:: 12. Iniciar el servidor Django
echo ==========================================
echo ✅ INICIANDO SERVIDOR DJANGO
echo ==========================================
python manage.py runserver

pause
endlocal
