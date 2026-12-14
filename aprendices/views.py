from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from aprendices.models import Aprendiz

# Create your views here.

# 1. Vista para listar todos los Aprendices
def aprendices(request):
    template = loader.get_template('aprendices.html')
    aprendices = Aprendiz.objects.all().values()
    context = {
        'aprendices_html': aprendices,
        'total_aprendices': aprendices.count()
    }

    return HttpResponse(template.render(context, request))

# 2. Vista para mostrar el detalle de un único Aprendiz según su ID
def detalle_aprendiz(request, aprendiz_id):
    aprendiz = Aprendiz.objects.get(id=aprendiz_id)
    template = loader.get_template('detalle_aprendiz.html')
    context = {
        'aprendiz': aprendiz
    }
    return HttpResponse(template.render(context, request))