from tempfile import template
from django.http import HttpResponse, request
from django.shortcuts import render
from django.template import context, loader

from .models import Usuario

# Create your views here.

def saludar(request):
    template = loader.get_template('saludar.html') 
    return HttpResponse(template.render())

# 1. Vista para listar todos los usuarios
def usuarios(request):
    template = loader.get_template('usuarios.html')
    usuarios = Usuario.objects.all().values()
    context = {
        'usuarios_html': usuarios,
        'total_usuarios': usuarios.count()
    }

    return HttpResponse(template.render(context, request))

# 2. Vista para mostrar el detalle de un único usuario según su ID
def detalle_usuario(request, usuario_id):
    usuario = Usuario.objects.get(id=usuario_id)
    template = loader.get_template('detalle_usuario.html')
    context = {
        'usuario': usuario
    }
    return HttpResponse(template.render(context, request))

# 3. Vista para filtrar usuarios por su nombre
def filtrar_usuarios(request, nombre):
    usuarios_filtrados = Usuario.objects.filter(nombre__icontains=nombre).values()
    template = loader.get_template('usuarios_filtrados.html')
    context = {
        'usuarios_filtrados': usuarios_filtrados,
    }
    return HttpResponse(template.render(context, request))


    
    
    
    
    
    


