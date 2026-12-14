from django.urls import path 
from . import views 

urlpatterns = [ 
    path('lista/', views.aprendices, name='lista_aprendices'),
    path('detalle/aprendiz/<int:aprendiz_id>/', views.detalle_aprendiz, name='detalle_aprendiz'),
]

