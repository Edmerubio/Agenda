"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# AQUÍ ESTÁ EL CAMBIO: agregamos registro_usuario después de index
from cuentas.views import index, registro_usuario 
from django.contrib.auth import views as auth_views
from django.conf.urls import handler404
from cuentas import views

handler404 = 'cuentas.views.error_404_view'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', auth_views.LoginView.as_view(template_name='cuentas/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('index/', index, name='index'),
    
    # Ahora que ya está importado arriba, esta línea funcionará perfecto
    path('crear-usuario/', registro_usuario, name='crear_usuario'),
    path('pacientes/', include('pacientes.urls')),
    #vistas para modificar usuarios
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/password/<int:user_id>/', views.cambiar_password, name='cambiar_password'),
    path('usuarios/estado/<int:user_id>/', views.alternar_estado_usuario, name='alternar_estado'),
]
