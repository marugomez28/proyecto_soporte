from django.db import models
from django.utils import timezone
import re

#función para generar el código de ticket automáticamente
def generar_codigo_ticket():
    ultimo_ticket = Ticket.objects.order_by('-id').first()
    if ultimo_ticket and ultimo_ticket.codigo_ticket:
        # Extrae el número del código anterior (ej. TK-0001 -> 1)
        try:
            ultimo_numero = int(ultimo_ticket.codigo_ticket.split('-')[1])
            nuevo_numero = ultimo_numero + 1
        except (IndexError, ValueError):
            nuevo_numero = 1
    else:
        nuevo_numero = 1
    return f'TK-{nuevo_numero:04d}'


class Ticket(models.Model):
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('pendiente', 'Pendiente'),
        ('terminado', 'Terminado'),
        ('cancelado', 'Cancelado'),
    ]

    # Datos del cliente (los únicos que pide el formulario público)
    nombre          = models.CharField(max_length=100)
    email           = models.EmailField()
    telefono        = models.CharField(max_length=20, blank=True)
    proyecto        = models.CharField(max_length=200, help_text='Nombre o descripción del proyecto')
    comentario      = models.TextField(verbose_name='Comentario inicial')

    # Control interno
    codigo_ticket   = models.CharField(max_length=8, unique=True, editable=False, default=generar_codigo_ticket)
    estado          = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo')
    creado          = models.DateTimeField(auto_now_add=True)
    actualizado     = models.DateTimeField(auto_now=True)

    
    notificado_creacion = models.BooleanField(default=False)

    class Meta:
        ordering = ['-creado']

    def __str__(self):
        return f'{self.codigo_ticket} - {self.nombre}'


class Comentario(models.Model):
    TIPO_AUTOR = [
        ('admin', 'Equipo'),
        ('cliente', 'Cliente'),
        ('sistema', 'Sistema'),
    ]

    ticket      = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='comentarios')
    autor       = models.CharField(max_length=20, choices=TIPO_AUTOR, default='admin')
    contenido   = models.TextField()
    creado      = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['creado']

    def __str__(self):
        return f'Comentario de {self.autor} en {self.ticket.codigo_ticket}'