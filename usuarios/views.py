from tempfile import template
from django.http import HttpResponse, request
from django.shortcuts import render
from django.template import context, loader

from .models import Usuario

# Nuevas importaciones para las vistas basadas en clases (CBVs)
from .forms import UsuarioForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import (TemplateView, ListView, CreateView, DetailView, UpdateView, DeleteView)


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


# Vistas basadas en clases (CBVs) ---------------------------------------------------------------------

# Vista del Panel Principal 
class DashboardView(TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Panel de Control'
        context['total_usuarios'] = Usuario.objects.count()
        context['usuarios_activos'] = Usuario.objects.filter(estado=True).count()
        context['usuarios_inactivos'] = Usuario.objects.filter(estado=False).count()
        context['usuarios_recientes'] = Usuario.objects.all().order_by('-id')[:5]
        return context


# READ (Listar): Obtiene todos los usuarios ordenados del más reciente al más antiguo.
class UsuarioListView(ListView):
    model = Usuario
    template_name = 'listar_usuarios.html'
    context_object_name = 'usuarios'     # Nombre de la variable que recibirá el ciclo {% for usuario in usuarios %} en el HTML
    ordering = ['-id']

# CREATE: Muestra un formulario para registrar un nuevo usuario y lo guarda en la base de datos.
class UsuarioCreateView(SuccessMessageMixin, CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'form_usuario.html'
    success_url = reverse_lazy('lista_usuarios')
    success_message = 'El usuario "%(nombre)s %(apellido)s" fue registrado correctamente.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Registrar Nuevo Usuario'
        context['accion'] = 'Crear'
        return context

    def form_invalid(self, form):
        messages.error(self.request, 'No se pudo registrar el usuario. Revisa los errores en el formulario.')
        return super().form_invalid(form)


# READ (Detalle): Muestra toda la información de un usuario específico.
class UsuarioDetailView(DetailView):
    model = Usuario
    template_name = 'detalle_usuario.html'
    context_object_name = 'usuario'
    pk_url_kwarg = 'usuario_id'  # Indica a DetailView que el parámetro en usuarios/urls.py se llama <int:usuario_id>


# UPDATE: Carga la instancia existente en UsuarioForm y actualiza sus datos.
class UsuarioUpdateView(SuccessMessageMixin, UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'form_usuario.html'
    pk_url_kwarg = 'usuario_id'
    success_url = reverse_lazy('lista_usuarios')
    success_message = 'Los datos de "%(nombre)s %(apellido)s" se actualizaron con éxito.'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Usuario: {self.object.nombre} {self.object.apellido}'
        context['accion'] = 'Actualizar'
        return context

    def form_invalid(self, form):
        messages.error(self.request, 'Error al actualizar. Verifica los campos marcados.')
        return super().form_invalid(form)

# DELETE: Elimina un usuario específico de la base de datos.
class UsuarioDeleteView(DeleteView):
    model = Usuario
    pk_url_kwarg = 'usuario_id'
    success_url = reverse_lazy('lista_usuarios')

    def form_valid(self, form):
        usuario = self.get_object()
        messages.warning(
            self.request,
            f'El usuario "{usuario.nombre} {usuario.apellido}" ha sido eliminado del sistema.'
        )
        return super().form_valid(form)


