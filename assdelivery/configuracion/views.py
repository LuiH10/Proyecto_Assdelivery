# configuracion/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash

@login_required
def configuracion_usuario(request):
    user = request.user  # SIEMPRE el usuario logueado

    if request.method == 'POST':
        nuevo_username = request.POST.get('nombre')
        nuevo_email = request.POST.get('email')
        nuevo_password = request.POST.get('password')

        # Cambiamos username y email
        if nuevo_username:
            user.username = nuevo_username
        if nuevo_email:
            user.email = nuevo_email

        # Si escribió contraseña nueva, la cambiamos
        if nuevo_password:
            user.set_password(nuevo_password)

        user.save()

        # Esto evita que te saque de la sesión al cambiar contraseña
        update_session_auth_hash(request, user)

        messages.success(request, 'Datos actualizados correctamente.')
        return redirect('configuracion_usuario')

    context = {
        'user': user
    }
    return render(request, 'configuracion/perfil.html', context)
