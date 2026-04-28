from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User #importamos el modelo de usuario 
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test

# Create your views here.

# El decorador asegura que si alguien escribe /index/ en el navegador
# sin haber iniciado sesión, Django lo mande al login automáticamente.
@login_required
def index(request):
    return render(request, 'cuentas/index.html')

def error_404_view(request, exception):
    return redirect('login')

@user_passes_test(lambda u: u.is_staff)
def registro_usuario(request):
    if request.method== 'POST':
        u_nombre = request.POST.get('usuario')
        u_pass = request.POST.get('password')
        u_confirm =request.POST.get('confirm_password')
        
        es_staff = request.POST.get('es_admin') == 'on'
        #control de errores
        if u_pass != u_confirm:
            messages.error(request, 'La contraseña no coincide')
        elif User.objects.filter(username=u_nombre).exists():
            messages.error(request, 'Nombre de usuario ya existe')
        else:
            #se crea el usuario en la base de datos 
            # 1. Creamos el usuario
            nuevo_user = User.objects.create_user(username=u_nombre, password=u_pass)
            
            # 2. Le asignamos el permiso según el checkbox
            nuevo_user.is_staff = es_staff
            # Si quieres que también pueda entrar al panel /admin/ de Django:
            nuevo_user.is_superuser = es_staff 
            
            nuevo_user.save()
            messages.success(request, f'Usuario {u_nombre} creado correctamente')
            return redirect('index')
    
    return render(request, 'cuentas/registro.html')

@user_passes_test(lambda u: u.is_staff)
def lista_usuarios(request):
    usuarios = User.objects.all() #todos los registros 
    return render(request, 'cuentas/lista_usuarios.html', {'usuarios':usuarios})

# para cambiar las contraseñas
@user_passes_test(lambda u: u.is_staff)
def cambiar_password(request, user_id):
    usuario = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        nueva_pass = request.POST.get('password')
        usuario.set_password(nueva_pass)#encripta el nuevo pass
        usuario.save()
        messages.success(request, f'Contraseña de {usuario.username} actualizada')
        return redirect('lista_usuarios')
    return render(request, 'cuentas/cambiar_password.html', {'usuario':usuario})

#activar y desactiar usuario 
@user_passes_test(lambda u: u.is_staff)
def alternar_estado_usuario(request, user_id):
    usuario_a_modificar = get_object_or_404(User, id=user_id)
    
    # Contamos cuántos administradores (staff) activos existen en total
    admins_activos = User.objects.filter(is_staff=True, is_active=True).count()

    # REGLA DE ORO: Si es admin, está activo y solo queda uno, no se puede desactivar
    if usuario_a_modificar.is_staff and usuario_a_modificar.is_active and admins_activos <= 1:
        messages.error(request, "Seguridad: No puedes desactivar al único administrador activo del sistema.")
        return redirect('lista_usuarios')

    # REGLA 2: No desactivarse a sí mismo
    if usuario_a_modificar == request.user:
        messages.error(request, "No puedes desactivar tu propia cuenta mientras estás en sesión.")
        return redirect('lista_usuarios')

    # Si pasa las reglas, cambiamos el estado
    usuario_a_modificar.is_active = not usuario_a_modificar.is_active
    usuario_a_modificar.save()
    
    estado = "activado" if usuario_a_modificar.is_active else "desactivado"
    messages.success(request, f"Usuario {usuario_a_modificar.username} ha sido {estado}.")

    return redirect('lista_usuarios')