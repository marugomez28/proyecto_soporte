from django import forms 
from .models import Ticket

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields=['nombre','email','telefono','proyecto','comentario']
        widgets={
            'comentarios':forms.Textarea(attrs={'rows':4}),
        }
        labels={
            'nombre': 'Nombre Completo',
            'email':'Correo electronico' ,
            'telefono':'Telefono Cel',
            'proyecto':'Proyecto Relacionado',
            'comentario':'Describa el problema que presenta',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'