from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('usuarios.urls')),
    path('inicio/', include('dashboard.urls')),
    path('clientes/', include('gestion_clientes.urls')),
    path('consultorias/', include('consultorias.urls')),
    path('facturas/', include('facturas.urls')),
    path('reportes/', include('reportes.urls')),
    path('configuracion/', include('configuracion.urls')),
]





