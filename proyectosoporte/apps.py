from django.apps import AppConfig


class ProyectosoporteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'proyectosoporte'

    def ready(self):
        import proyectosoporte.emails
