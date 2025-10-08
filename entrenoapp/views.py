from django.http import HttpResponse
from django.shortcuts import render
from .forms import ContactForm

def form(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Extraemos los datos limpios del formulario
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Puedes guardarlos en BD, enviar email, etc.
            # Por ahora solo devolvemos una respuesta
            return HttpResponse(f"Recibido: {name}, {email}, {message}")
        else:
            return HttpResponse(f"Datos incorrectos: {form.errors}")
    else:
        form = ContactForm()

    return render(request, "entrenoapp/form.html", {"form": form})
