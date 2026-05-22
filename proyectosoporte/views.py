from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView,DetailView,View
from django.db.models import  Q
from .models import Ticket,Comentario
from .forms import TicketForm

# Create your views here.
class CrearTicketView(CreateView):
    model:Ticket
    form_class=TicketForm
    template_name ='proyectosoporte/crear_ticket.html'
    success_url=reverse_lazy('proyectosoporte:consulta')
    def form_valid(self, form):
        return super().form_valid(form)

# --- Vista 2: Consulta por email/teléfono ---
class ConsultarTicketView(View):
    template_name = 'proyectosoporte/consulta.html'

    def get(self, request):
        # Muestra el formulario de búsqueda vacío
        return render(request, self.template_name, {'resultados': None})

    def post(self, request):
        email = request.POST.get('email', '').strip()
        telefono = request.POST.get('telefono', '').strip()
        if email or telefono:
            filtro = Q()
            if email:
                filtro |= Q(email__iexact=email)
            if telefono:
                filtro |= Q(telefono__iexact=telefono)
            resultados = Ticket.objects.filter(filtro).order_by('-creado')
        else:
            resultados = Ticket.objects.none()
        return render(request, self.template_name, {
            'resultados': resultados,
            'email': email,
            'telefono': telefono,
        })
# --- Vista 3: Detalle del ticket (público) ---
class DetalleTicketView(DetailView):
    model = Ticket
    template_name = 'proyectosoporte/detalle.html'
    context_object_name = 'ticket'

    def get_object(self, queryset=None):
        # Permitimos buscar por código de ticket (ej. TK-0001)
        codigo = self.kwargs.get('codigo')
        return get_object_or_404(Ticket, codigo_ticket=codigo)

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        contenido = request.POST.get('contenido', '').strip()
        if contenido:
            Comentario.objects.create(
                ticket=self.object,
                autor='cliente',
                contenido=contenido
            )
            # Aquí después activaremos notificaciones
        return redirect('proyectosoporte:detalle', codigo=self.object.codigo_ticket)
    
