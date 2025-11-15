from django.shortcuts import render
from gestion_clientes.models import Cliente # type: ignore
from consultorias.models import Consultoria # pyright: ignore
from facturas.models import Factura # type: ignore

def inicio_admin(request):
    # Datos reales del panel principal
    datos = {
        'clientes': Cliente.objects.count(),
        'consultorias': Consultoria.objects.count(),
        'facturas_emitidas': Factura.objects.filter(estado='pagada').count(),
        'facturas_pendientes': Factura.objects.filter(estado='pendiente').count(),
        'reportes': 5,
    }
    return render(request, 'dashboard/inicio_admin.html', datos)


