from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from django.contrib.auth.models import User

# 📋 Lista + creación de clientes
def lista_clientes(request):
    if request.method == 'POST':
        # Si el usuario envía el formulario, crear nuevo cliente
        nombre = request.POST.get('nombre')
        empresa = request.POST.get('empresa')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        estado = request.POST.get('estado')
        asignado_id = request.POST.get('asignado')

        asignado = User.objects.filter(id=asignado_id).first() if asignado_id else None

        Cliente.objects.create(
            asignado=asignado,
            nombre=nombre,
            empresa=empresa,
            correo=correo,
            telefono=telefono,
            estado=estado
        )
        return redirect('lista_clientes')

    clientes = Cliente.objects.all().order_by('id')
    consultores = User.objects.all()
    return render(request, 'gestion_clientes/lista_clientes.html', {
        'clientes': clientes,
        'consultores': consultores
    })


# 🗑️ Eliminar cliente
def eliminar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    cliente.delete()
    return redirect('lista_clientes')


# 🔄 Cambiar estado del cliente
def cambiar_estado_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in ['activo', 'inactivo', 'pendiente']:
            cliente.estado = nuevo_estado
            cliente.save()
    return redirect('lista_clientes')


