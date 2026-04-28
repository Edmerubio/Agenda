from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from pacientes.models import Paciente
from django.contrib import messages
from datetime import date, datetime


# 1. UNIFICAMOS registrar_paciente y agregamos el campo GENERO
@login_required
def registrar_paciente(request):
    if request.method == 'POST':
        nuevo_paciente = Paciente(
            nombre=request.POST.get('nombre'),
            apellido_paterno=request.POST.get('apellido_p'),
            apellido_materno=request.POST.get('apellido_m'),
            genero=request.POST.get('genero'),
            fecha_nacimiento=request.POST.get('nacimiento'),
            telefono=request.POST.get('tel'),
            tipo_registro=request.POST.get('tipo'),
            estado_carta=request.POST.get('carta'),
            contacto_emergencia=request.POST.get('contacto'),
            fecha_hora_cita=request.POST.get('cita'),
            notas=request.POST.get('notas')
        )
        nuevo_paciente.save()
        messages.success(request, 'Registro guardado con éxito')
        return redirect('ver_pacientes')
    
    # Consulta para los últimos 3 (esto se ejecuta en el GET)
    ultimos_3 = Paciente.objects.filter(activo=True).order_by('-id')[:3]
    return render(request, 'pacientes/registro_pac.html', {'ultimos_3': ultimos_3})

@login_required
def ver_pacientes(request):
    # Agregamos la lógica para que la lista no esté vacía
    pacientes = Paciente.objects.filter(activo=True).order_by('-fecha_creacion')
    return render(request, 'pacientes/lista_pacientes.html', {'pacientes': pacientes})

@login_required
def agenda_diaria(request):
    fecha_str = request.GET.get('fecha')
    if fecha_str:
        try:
            dia_seleccionado = datetime.strptime(fecha_str, '%Y-%m-%d').date()
        except ValueError:
            dia_seleccionado = date.today()
    else:
        dia_seleccionado = date.today()
        
    citas = Paciente.objects.filter(
        fecha_hora_cita__date=dia_seleccionado,
        activo=True
    ).order_by('fecha_hora_cita')
    
    # Agregamos .order_by para que aparezcan en orden cronológico
    dias_con_citas = Paciente.objects.filter(activo=True).values_list(
        'fecha_hora_cita__date', flat=True
    ).distinct().order_by('fecha_hora_cita__date')
    
    dias_con_citas_json = [d.strftime('%Y-%m-%d') for d in dias_con_citas]
    
    contexto = {
        'citas': citas,
        'dia_seleccionado': dia_seleccionado,
        'dias_con_citas': dias_con_citas_json # Esta es la lista que usaremos
    }
    return render(request, 'pacientes/agenda.html', contexto)


@login_required
def editar_paciente(request, pk):
    #busqueda de paciente
    paciente = get_object_or_404(Paciente, pk = pk)
    
    if request.method == 'POST':
        paciente.nombre = request.POST.get('nombre')
        paciente.apellido_paterno = request.POST.get('apellido_p')
        paciente.apellido_materno = request.POST.get('apellido_m')
        paciente.genero= request.POST.get('genero')
        paciente.fecha_nacimiento =request.POST.get('nacimiento')
        paciente.telefono = request.POST.get('tel')
        paciente.tipo_registro = request.POST.get('tipo')
        paciente.estado_carta =request.POST.get('carta')
        paciente.contacto_emergencia = request.POST.get('contacto')
        paciente.fecha_hora_cita = request.POST.get('cita')
        paciente.notas = request.POST.get('notas')
        
        paciente.save()
        messages.success(request, f'Paciente {paciente.nombre} actualizado')
        return redirect('ver_pacientes')
    
    return render(request, 'pacientes/editar_paciente.html', {'paciente':paciente})

@login_required
def eliminar_paciente(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    nombre_borrado = paciente.nombre
    
    #borrado del registro 
    paciente.delete()
    
    messages.error(request, f'El paciente {nombre_borrado} ha sido eliminado')
    return redirect('ver_pacientes')
        


    
        