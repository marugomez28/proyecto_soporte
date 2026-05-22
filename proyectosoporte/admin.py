from django.contrib import admin
from .models import Ticket, Comentario

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['codigo_ticket', 'nombre', 'email', 'estado', 'creado']
    list_filter = ['estado', 'creado']
    search_fields = ['codigo_ticket', 'nombre', 'email']

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['ticket', 'autor', 'creado']
    list_filter = ['autor']