) Preparación (Windows)
    1. Instala Python 3 (ya lo tienes).
    2. Instala VS Code.
    3. Abre una carpeta vacía donde crearás el proyecto, por ejemplo:
C:\Users\TUUSUARIO\Desktop\ENTRENO3
    4. Abre esa carpeta con VS Code (Archivo → Abrir carpeta).
    5. Abre la Terminal integrada (Ctrl + ñ o Ctrl + J).
🔎 Si usas PowerShell y te da el error de ExecutionPolicy, evita PowerShell usando siempre:
call .venv\Scripts\activate.bat (y no Activate.ps1).

@echo off
chcp 65001 >nul
title 🧠 CREANDO PROYECTO DJANGO AUTOMÁTICAMENTE
echo ==========================================
echo   🚀 CREANDO ENTORNO VIRTUAL Y PROYECTO DJANGO
echo ==========================================

REM --- 1️⃣ CREAR ENTORNO VIRTUAL ---
echo 🔧 Creando entorno virtual...
python -m venv .venv
call .venv\Scripts\activate

REM --- 2️⃣ INSTALAR DJANGO ---
echo 📦 Instalando Django...
pip install --upgrade pip >nul
pip install django >nul

REM --- 3️⃣ CREAR PROYECTO Y APP ---
echo 📁 Creando proyecto entrenoproj...
django-admin startproject entrenoproj .

echo 📁 Creando aplicación entrenoapp...
python manage.py startapp entrenoapp

REM --- 4️⃣ AGREGAR APP AL settings.py ---
echo 🧩 Registrando app entrenoapp en settings.py...
powershell -Command "(Get-Content entrenoproj\settings.py) -replace 'INSTALLED_APPS = \[', 'INSTALLED_APPS = [`n    '\''entrenoapp\'', ' | Set-Content entrenoproj\settings.py"

REM --- 5️⃣ HACER MIGRACIONES ---
echo ⚙️ Aplicando migraciones...
python manage.py makemigrations >nul
python manage.py migrate >nul

REM --- 6️⃣ CREAR SUPERUSUARIO (opcional, lo puedes saltar si quieres hacerlo tú) ---
echo 👤 Creando superusuario admin...
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'admin')" >nul 2>&1

REM --- 7️⃣ MOSTRAR INFO ---
echo ==========================================
echo ✅ PROYECTO CREADO CORRECTAMENTE
echo ------------------------------------------
echo 🌍 Servidor en: http://127.0.0.1:8000/
echo 📄 Admin:       /admin/
echo 📩 Formulario:  /
echo 📋 Lista:       /lista/
echo Usuario admin: admin
echo Clave:          admin
echo ==========================================

REM --- 8️⃣ ARRANCAR SERVIDOR ---
echo 🏃 Iniciando servidor Django...
python manage.py runserver

pause


2) Opción B: Paso a paso manual (para aprender bien)
2.1 Crear entorno y proyecto
python -m venv .venv
.venv\Scripts\activate.bat

pip install django
django-admin startproject entrenoproj .
python manage.py startapp entrenoapp
2.2 Registrar la app en entrenoproj/settings.py
INSTALLED_APPS = [
    'entrenoapp',  # 👈 añade esto
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
2.3 “Hola mundo”
entrenoapp/views.py
from django.http import HttpResponse
def index(request):
    return HttpResponse("¡Hola mundo desde Django!")
entrenoapp/urls.py
from django.urls import path
from . import views
urlpatterns = [
    path('hola/', views.index, name='hola'),
]
entrenoproj/urls.py
from django.contrib import admin
from django.urls import include, path
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('entrenoapp.urls')),
]
Servidor:
python manage.py migrate
python manage.py runserver
Visita: /hola
2.4 Formulario que guarda datos
entrenoapp/models.py
from django.db import models
class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    def __str__(self):
        return self.nombre
entrenoapp/forms.py
from django import forms
from .models import Contacto
class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ['nombre', 'correo']
entrenoapp/views.py (añade esta vista)
from django.shortcuts import render
from .forms import ContactoForm

def contacto(request):
    enviado = False
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            enviado = True
    else:
        form = ContactoForm()
    return render(request, 'formulario.html', {'form': form, 'enviado': enviado})
templates (carpeta: entrenoapp/templates/)
formulario.html
<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Formulario</title></head>
<body>
  <h1>Formulario de Contacto</h1>
  {% if enviado %}<p><strong>¡Gracias! Guardado.</strong></p>{% endif %}
  <form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Enviar</button>
  </form>
  <p><a href="/lista/">Ver lista</a> · <a href="/hola/">Hola mundo</a></p>
</body>
</html>
rutas (entrenoapp/urls.py)
from django.urls import path
from . import views
urlpatterns = [
    path('', views.contacto, name='contacto'),  # raíz = formulario
    path('hola/', views.index, name='hola'),
]
migraciones
python manage.py makemigrations entrenoapp
python manage.py migrate
python manage.py runserver
2.5 Página para ver los datos guardados
entrenoapp/views.py (añade al final)
from .models import Contacto
def lista_contactos(request):
    contactos = Contacto.objects.all()
    return render(request, 'lista.html', {'contactos': contactos})
entrenoapp/templates/lista.html
<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Lista</title></head>
<body>
  <h1>Contactos guardados</h1>
  {% if contactos %}
    <ul>{% for c in contactos %}<li><strong>{{ c.nombre }}</strong> — {{ c.correo }}</li>{% endfor %}</ul>
  {% else %}
    <p>No hay contactos.</p>
  {% endif %}
  <p><a href="/">Volver al formulario</a></p>
</body>
</html>
entrenoapp/urls.py (añade ruta)
urlpatterns = [
    path('', views.contacto, name='contacto'),
    path('hola/', views.index, name='hola'),
    path('lista/', views.lista_contactos, name='lista_contactos'),
]

3) Panel de administración (/admin)
entrenoapp/admin.py
from django.contrib import admin
from .models import Contacto

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'correo')
    search_fields = ('nombre', 'correo')
Crear usuario admin:
python manage.py createsuperuser
Entrar:
    • Servidor: python manage.py runserver
    • Navegador: http://127.0.0.1:8000/admin
    • Verás ENTRENOAPP → Contactos con tus registros.

4) Cómo correr y detener el servidor
    • Iniciar: python manage.py runserver
    • Otro puerto (opcional): python manage.py runserver 8001
    • Detener: Ctrl + C en la misma terminal.

5) Verificar y depurar (checklist)
    • No aparece “Hola mundo”
Revisa entrenoproj/urls.py que incluya la app:
      path('', include('entrenoapp.urls')),
    • Error no such table: entrenoapp_contacto
Faltan migraciones:
      python manage.py makemigrations entrenoapp
      python manage.py migrate
    • Error ...isn't in INSTALLED_APPS
Añade 'entrenoapp' en INSTALLED_APPS.
    • Formulario no guarda
        ◦ En views.py: debe existir form.save() dentro de if form.is_valid():
        ◦ En formulario.html: <form method="POST"> y {% csrf_token %}
        ◦ Comprueba con shell:
          python manage.py shell
          >>> from entrenoapp.models import Contacto
          >>> Contacto.objects.all()
    • PowerShell bloquea el venv
Usa call .venv\Scripts\activate.bat (no Activate.ps1).

6) Mini chuleta (comandos)
# crear venv + activar
python -m venv .venv
.venv\Scripts\activate.bat

# instalar Django
pip install django

# proyecto + app
django-admin startproject entrenoproj .
python manage.py startapp entrenoapp

# migraciones
python manage.py makemigrations
python manage.py migrate

# server
python manage.py runserver

# admin
python manage.py createsuperuser

7) Ideas para seguir aprendiendo
    • Añadir campo mensaje y fecha al modelo Contacto.
    • Enviar email al guardar el formulario.
    • Usar Bootstrap para tener estilos rápidos.
    • Crear validaciones personalizadas (por ejemplo, validar formato de nombre).
    • Hacer tests básicos (tests.py) para la vista del formulario.
