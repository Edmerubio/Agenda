from django.db import models

# Create your models here.
class Paciente(models.Model):
    # se define las opciones para los menus desplegables
    
    OPCIONES_TIPO= [
        ('Empresa', 'Empresa'),
        ('Aseguradora', 'Aseguradora'),
        ('Particular', 'Particular'),
    ]
    
    OPCIONES_CARTA = [
        ('Enviada', 'Carta Pase Enviada'),
        ('Sin Carta', 'Sin Carta'),
        ('Pagado', 'Pagado'),
        ('A Cobro', 'A Cobro'),
    ]
    
    GENERO_OPCIONES =[
        ('M', 'Masculino'),
        ('F', 'Femenino')
    ]
    
    #campos para la informacion del paciente
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100)
    genero =models.CharField(max_length=1, choices=GENERO_OPCIONES, default='M')
    #campos de contacto
    fecha_nacimiento = models.DateField()
    telefono = models.CharField(max_length=15)
    
    #Menus
    tipo_registro = models.CharField(max_length=20, choices=OPCIONES_TIPO)
    estado_carta = models.CharField(max_length=20, choices=OPCIONES_CARTA)
    
    contacto_emergencia = models.CharField(max_length=100, blank= True, null= True)
    
    #campo para cita 
    fecha_hora_cita = models.DateTimeField()
    notas = models.TextField(blank=True, null=True)
    
    #control de borrado
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    #esta clase nos permite ordenar por el horario 
    class Meta:
        ordering = ['fecha_hora_cita']
    def __str__(self):
        return f'{self.nombre} {self.apellido_paterno}'