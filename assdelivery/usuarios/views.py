# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User


def login_view(request):
    if request.method == 'POST':
        identificador = request.POST.get('identificador')
        password = request.POST.get('password')

        user = authenticate(request, username=identificador, password=password)

        # Si no existe, probar email
        if user is None and '@' in identificador:
            try:
                user_obj = User.objects.get(email=identificador)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

        if user is not None:
            login(request, user)
            return redirect('inicio')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')

    return render(request, 'usuarios/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')
