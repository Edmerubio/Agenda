from django.urls import path
from . import views

urlpatterns =[
    # el nombre registrar paciene es el que usaremes en los botenes del index
    path('nuevo/', views.registrar_paciente, name='registrar_paciente'),
    path('lista/', views.ver_pacientes, name='ver_pacientes'),
    path('agenda/', views.agenda_diaria, name='agenda_diaria'),
    path('editar/<int:pk>/', views.editar_paciente, name='editar_paciente'),
    path('eliminar/<int:pk>/', views.eliminar_paciente, name='eliminar_paciente'),
]