
from django.core.mail import EmailMultiAlternatives
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.template.loader import render_to_string
from django.conf import settings
from .models import Ticket
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Ticket)
def enviar_correo_nuevo_ticket(sender, instance, created, **kwargs):
    if not created:
        return

    #envio admin 
    try:
        html_admin = render_to_string('proyectosoporte/nuevo_ticket.html', {'ticket': instance})
        admin_email = getattr(settings, 'ADMIN_EMAIL', 'soporte@mgdbitforge.cloud')

        email_admin = EmailMultiAlternatives(
            subject=f'Nuevo ticket: {instance.codigo_ticket}',
            body=f'Nuevo ticket de {instance.nombre} ({instance.codigo_ticket})',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[admin_email],
        )
        email_admin.attach_alternative(html_admin, "text/html")
        email_admin.send()
    except Exception as e:
        logger.error(f"Error al enviar correo al admin: {e}")

    #envio cliente 
    try:
        html_cliente = render_to_string('proyectosoporte/email/nuevo_ticket_cliente.html', {'ticket': instance})
        texto_cliente = f'Hemos recibido tu solicitud. Tu código de ticket es {instance.codigo_ticket}.'

        email_cliente = EmailMultiAlternatives(
            subject=f'Confirmación de ticket: {instance.codigo_ticket}',
            body=texto_cliente,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[instance.email],     
        )
        email_cliente.attach_alternative(html_cliente, "text/html")
        email_cliente.send()
    except Exception as e:
        logger.error(f"Error al enviar correo al cliente: {e}")