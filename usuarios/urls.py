from django.urls import path 
from . import views 

urlpatterns = [ 
    path('saludar/', views.saludar, name='saludo'), 
    
    #Vistas Basadas en Clases (CBVs), cada clase debe invocarse utilizando el método .as_view(). 
    path('lista/', views.UsuarioListView.as_view(), name='lista_usuarios'),
    path('crear/', views.UsuarioCreateView.as_view(), name='crear_usuario'),
    path('<int:usuario_id>/', views.UsuarioDetailView.as_view(), name='detalle_usuario'),
    path('<int:usuario_id>/editar/', views.UsuarioUpdateView.as_view(), name='editar_usuario'),
    path('<int:usuario_id>/eliminar/', views.UsuarioDeleteView.as_view(), name='eliminar_usuario'),
]

