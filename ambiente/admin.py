from django.contrib import admin

# Register your models here.
from .models import tecnico, cursos, certificados
admin.site.register(tecnico)
admin.site.register(cursos)
admin.site.register(certificados)
