from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_consultorias, name='lista_consultorias'),
    path('eliminar/<int:consultoria_id>/', views.eliminar_consultoria, name='eliminar_consultoria'),
    path('cambiar-estado/<int:consultoria_id>/', views.cambiar_estado_consultoria, name='cambiar_estado_consultoria'),

]
