from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from gestion_clientes.models import Cliente
from .models import Consultoria

def lista_consultorias(request):
    # 🧾 Crear una nueva consultoría desde el modal
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        descripcion = request.POST.get('descripcion')
        estado = request.POST.get('estado')

        cliente = Cliente.objects.filter(id=cliente_id).first()

        if cliente:
            Consultoria.objects.create(
                cliente=cliente,
                descripcion=descripcion,
                estado=estado
            )
        return redirect('lista_consultorias')

    consultorias = Consultoria.objects.all().order_by('-id')
    clientes = Cliente.objects.all()
    consultores = User.objects.all()

    return render(request, 'consultorias/lista_consultorias.html', {
        'consultorias': consultorias,
        'clientes': clientes,
        'consultores': consultores,
    })


# 🗑️ Eliminar consultoría
def eliminar_consultoria(request, consultoria_id):
    consultoria = get_object_or_404(Consultoria, id=consultoria_id)
    consultoria.delete()
    return redirect('lista_consultorias')

# 🔄 Cambiar estado de la consultoría
def cambiar_estado_consultoria(request, consultoria_id):
    consultoria = get_object_or_404(Consultoria, id=consultoria_id)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in ['Por iniciar', 'En proceso', 'En revisión', 'Completada']:
            consultoria.estado = nuevo_estado
            consultoria.save()
    return redirect('lista_consultorias')
