from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
import tempfile
import pandas as pd
from .models import Reporte



def lista_reportes(request):
    if request.method == 'POST':
        consultor_nombre = request.POST.get('consultor')
        descripcion = request.POST.get('descripcion')
        estado = request.POST.get('estado')

        # Buscar el usuario por nombre de usuario
        consultor = User.objects.filter(username=consultor_nombre).first()

        # Si no existe, no crashea, simplemente no lo asigna
        Reporte.objects.create(
            consultor=consultor,
            descripcion=descripcion,
            estado=estado
        )
        return redirect('lista_reportes')

    reportes = Reporte.objects.all().order_by('-id')
    return render(request, 'reportes/lista_reportes.html', {
    'reportes': reportes,
    'users': User.objects.all()
})






# 🔄 Cambiar estado del reporte
from django.shortcuts import get_object_or_404

def cambiar_estado_reporte(request, reporte_id):
    reporte = get_object_or_404(Reporte, id=reporte_id)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in ['pendiente', 'en_proceso', 'completado']:
            reporte.estado = nuevo_estado
            reporte.save()
    return redirect('lista_reportes')



# 📄 Descargar PDF
def reporte_pdf(request, reporte_id):
    reporte = get_object_or_404(Reporte, id=reporte_id)
    html_string = render_to_string('reportes/reporte_pdf.html', {'reporte': reporte})
    html = HTML(string=html_string)
    pdf = html.write_pdf()

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=reporte_{reporte.id}.pdf'
    return response


# 📊 Descargar Excel
def reporte_excel(request, reporte_id):
    reporte = get_object_or_404(Reporte, id=reporte_id)
    data = {
        'ID': [reporte.id],
        'Consultor': [reporte.consultor_id],
        'Fecha de Emisión': [reporte.fecha_emision],
        'Descripción': [reporte.descripcion],
        'Estado': [reporte.estado],
    }
    df = pd.DataFrame(data)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename=reporte_{reporte.id}.xlsx'
    df.to_excel(response, index=False)
    return response

from django.shortcuts import get_object_or_404

def eliminar_reporte(request, reporte_id):
    """Elimina un reporte del sistema"""
    reporte = get_object_or_404(Reporte, id=reporte_id)
    reporte.delete()
    return redirect('lista_reportes')

