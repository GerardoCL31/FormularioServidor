) Preparación (Windows)
    1. Instala Python 3 (ya lo tienes).
    2. Instala VS Code.
    3. Abre una carpeta vacía donde crearás el proyecto, por ejemplo:
C:\Users\TUUSUARIO\Desktop\ENTRENO3
    4. Abre esa carpeta con VS Code (Archivo → Abrir carpeta).
    5. Abre la Terminal integrada (Ctrl + ñ o Ctrl + J).
🔎 Si usas PowerShell y te da el error de ExecutionPolicy, evita PowerShell usando siempre:
call .venv\Scripts\activate.bat (y no Activate.ps1).

1) Opción A: TODO automático con un .bat (recomendado)
1.1 Crea el archivo entreno_auto_final.bat en la carpeta vacía
Copia tal cual:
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

:: 4. requirements.txt
pip freeze > requirements.txt

:: 5. Crear proyecto (si no existe)
if not exist %PROYECTO% (
    echo 🔹 Creando proyecto %PROYECTO%...
    django-admin startproject %PROYECTO% .
)

:: 6. Crear app (si no existe)
if not exist %APP% (
    echo 🔹 Creando app %APP%...
    python manage.py startapp %APP%
)

:: 7. MODELO (guarda datos del formulario)
> %APP%\models.py echo from django.db import models
>>%APP%\models.py echo.
>>%APP%\models.py echo class Contacto(models.Model):
>>%APP%\models.py echo     nombre = models.CharField(max_length=100)
>>%APP%\models.py echo     correo = models.EmailField()
>>%APP%\models.py echo.
>>%APP%\models.py echo     def __str__(self):
>>%APP%\models.py echo         return self.nombre

:: 8. FORM (ModelForm)
> %APP%\forms.py echo from django import forms
>>%APP%\forms.py echo from .models import Contacto
>>%APP%\forms.py echo.
>>%APP%\forms.py echo class ContactoForm(forms.ModelForm):
>>%APP%\forms.py echo     class Meta:
>>%APP%\forms.py echo         model = Contacto
>>%APP%\forms.py echo         fields = ['nombre', 'correo']

:: 9. VISTAS (hola mundo + formulario + lista)
> %APP%\views.py echo from django.http import HttpResponse
>>%APP%\views.py echo from django.shortcuts import render
>>%APP%\views.py echo from .forms import ContactoForm
>>%APP%\views.py echo from .models import Contacto
>>%APP%\views.py echo.
>>%APP%\views.py echo def index(request):
>>%APP%\views.py echo     return HttpResponse("¡Hola mundo desde Django!")
>>%APP%\views.py echo.
>>%APP%\views.py echo def contacto(request):
>>%APP%\views.py echo     enviado = False
>>%APP%\views.py echo     if request.method == 'POST':
>>%APP%\views.py echo         form = ContactoForm(request.POST)
>>%APP%\views.py echo         if form.is_valid():
>>%APP%\views.py echo             form.save()
>>%APP%\views.py echo             enviado = True
>>%APP%\views.py echo     else:
>>%APP%\views.py echo         form = ContactoForm()
>>%APP%\views.py echo     return render(request, 'formulario.html', {'form': form, 'enviado': enviado})
>>%APP%\views.py echo.
>>%APP%\views.py echo def lista_contactos(request):
>>%APP%\views.py echo     contactos = Contacto.objects.all()
>>%APP%\views.py echo     return render(request, 'lista.html', {'contactos': contactos})

:: 10. URLs de la app
> %APP%\urls.py echo from django.urls import path
>>%APP%\urls.py echo from . import views
>>%APP%\urls.py echo.
>>%APP%\urls.py echo urlpatterns = [
>>%APP%\urls.py echo     path('', views.contacto, name='contacto'),  ^&^& rem la raíz muestra formulario
>>%APP%\urls.py echo     path('hola/', views.index, name='hola'),    ^&^& rem hola mundo
>>%APP%\urls.py echo     path('lista/', views.lista_contactos, name='lista'),
>>%APP%\urls.py echo ]

:: 11. URLs del proyecto (incluye la app)
> %PROYECTO%\urls.py echo from django.contrib import admin
>>%PROYECTO%\urls.py echo from django.urls import include, path
>>%PROYECTO%\urls.py echo
>>%PROYECTO%\urls.py echo urlpatterns = [
>>%PROYECTO%\urls.py echo     path('admin/', admin.site.urls),
>>%PROYECTO%\urls.py echo     path('', include('%APP%.urls')),
>>%PROYECTO%\urls.py echo ]

:: 12. Añadir la app a settings.py si falta
powershell -Command ^
 "$c=Get-Content '%PROYECTO%\settings.py';$l='    ''%APP%'',';if($c -notmatch [regex]::Escape($l)){ $c=$c -replace 'INSTALLED_APPS = \[','INSTALLED_APPS = [`n'+$l';'; $c|Set-Content '%PROYECTO%\settings.py'}"

:: 13. Templates (HTML)
if not exist %APP%\templates mkdir %APP%\templates
> %APP%\templates\formulario.html echo ^<!doctype html^>^<html lang="es"^>^<head^>^<meta charset="utf-8"^>^<title^>Formulario^</title^>^</head^>^<body^>
>>%APP%\templates\formulario.html echo ^<h1^>Formulario de Contacto^</h1^>
>>%APP%\templates\formulario.html echo ^{% if enviado %^}^<p^><strong^>¡Gracias! Guardado.^</strong^>^</p^>^{% endif %}
>>%APP%\templates\formulario.html echo ^<form method="POST"^>^{% csrf_token %^}{{ form.as_p }}^<button type="submit"^>Enviar^</button^>^</form^>
>>%APP%\templates\formulario.html echo ^<p^>Ver ^<a href="/lista/"^>lista de contactos^</a^> o ^<a href="/hola/"^>hola mundo^</a^>.^</p^>
>>%APP%\templates\formulario.html echo ^</body^>^</html^>

> %APP%\templates\lista.html echo ^<!doctype html^>^<html lang="es"^>^<head^>^<meta charset="utf-8"^>^<title^>Lista^</title^>^</head^>^<body^>
>>%APP%\templates\lista.html echo ^<h1^>Contactos guardados^</h1^>
>>%APP%\templates\lista.html echo ^{% if contactos %^}^<ul^>^{% for c in contactos %^}^<li^>^<strong^>{{ c.nombre }}^</strong^> — {{ c.correo }}^</li^>^{% endfor %}^</ul^>^{% else %^}^<p^>Aún no hay contactos.^</p^>^{% endif %}
>>%APP%\templates\lista.html echo ^<p^>Volver al ^<a href="/"^>formulario^</a^>.^</p^>
>>%APP%\templates\lista.html echo ^</body^>^</html^>

:: 14. Migraciones (crea tablas, incluido Contacto)
echo 🔹 Migrando...
python manage.py makemigrations %APP%
python manage.py migrate

:: 15. Ejecutar servidor
echo ==========================================
echo ✅ Servidor en http://127.0.0.1:8000/
echo    - Formulario: /
echo    - Hola mundo: /hola/
echo    - Lista: /lista/
echo    - Admin: /admin/
echo ==========================================
python manage.py runserver

endlocal
1.2 Ejecuta el .bat
    • Doble clic → cuando veas Starting development server… abre:
        ◦ Formulario: http://127.0.0.1:8000/
        ◦ Hola mundo: http://127.0.0.1:8000/hola/
        ◦ Lista contactos: http://127.0.0.1:8000/lista/
        ◦ Admin: http://127.0.0.1:8000/admin/
Para detener el servidor: pon el cursor en esa consola y pulsa Ctrl + C.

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
