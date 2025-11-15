from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User

def login_view(request):
    if request.method == 'POST':
        identificador = request.POST.get('identificador')  # puede ser usuario o correo
        password = request.POST.get('password')

        # Buscar por correo o username
        try:
            if '@' in identificador:  # si contiene @, asumimos que es correo
                user_obj = User.objects.get(email=identificador)
            else:
                user_obj = User.objects.get(username=identificador)
            username = user_obj.username
        except User.DoesNotExist:
            username = None

        # Intentar autenticar con las credenciales
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"👋 Bienvenido, {user.first_name or user.username}")
            return redirect('inicio_admin')
        else:
            messages.error(request, "❌ Usuario, correo o contraseña incorrectos.")

    return render(request, 'usuarios/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "👋 Has cerrado sesión correctamente.")
    return redirect('login_view')


