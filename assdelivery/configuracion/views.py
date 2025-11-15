from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages

@login_required
def configuracion_usuario(request):
    user = request.user

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        password = request.POST.get('password')

        cambios = False

        if nombre and nombre != user.first_name:
            user.first_name = nombre
            cambios = True
        
        if correo and correo != user.email:
            user.email = correo
            cambios = True
        
        # Si cambió la contraseña
        if password and len(password) > 0:
            user.set_password(password)
            cambios = True
            user.save()
            # ⚡ ESTO ES CLAVE: mantiene la sesión activa después de cambiar contraseña
            update_session_auth_hash(request, user)
            messages.success(request, "✅ Contraseña actualizada correctamente.")
        elif cambios:
            user.save()
            messages.success(request, "✅ Cambios guardados correctamente.")
        else:
            messages.info(request, "ℹ️ No se realizaron cambios.")

        return redirect('configuracion_usuario')  # Vuelve a la misma página

    return render(request, 'configuracion/perfil.html')
