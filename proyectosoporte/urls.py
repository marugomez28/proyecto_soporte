from django.urls import path
from . import views

app_name = 'proyectosoporte'

urlpatterns = [
    path('', views.CrearTicketView.as_view(), name='crear'),
    path('consulta/', views.ConsultarTicketView.as_view(), name='consulta'),
    path('consulta/<str:codigo>/', views.DetalleTicketView.as_view(), name='detalle'),
]