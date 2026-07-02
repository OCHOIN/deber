from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index),
    # Técnicos
    path('listarTecnicos/', views.listarTecnicos),
    path('crearTecnico/', views.crearTecnico),
    path('editarTecnico/<int:id>/', views.editarTecnico),
    path('eliminarTecnico/<int:id>/', views.eliminarTecnico),

    # Cursos
    path('listarCursos/', views.listarCursos),
    path('crearCurso/', views.crearCurso),
    path('editarCurso/<int:id>/', views.editarCurso),
    path('eliminarCurso/<int:id>/', views.eliminarCurso),

    # Certificados
    path('listarCertificados/', views.listarCertificados),
    path('crearCertificado/', views.crearCertificado),
    path('editarCertificado/<int:id>/', views.editarCertificado),
    path('eliminarCertificado/<int:id>/', views.eliminarCertificado),

    # Certificados adicionales
    path('descargarCertificado/<int:id>/', views.descargarCertificado),
    path('verCertificado/<int:id>/', views.verCertificadoPublico),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)