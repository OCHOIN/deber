from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    # Técnicos
    path('listarTecnicos/', views.listarTecnicos),
    path('editarTecnico/<int:id>/', views.editarTecnico),
    path('eliminarTecnico/<int:id>/', views.eliminarTecnico),

    # Cursos
    path('listarCursos/', views.listarCursos),
    path('editarCurso/<int:id>/', views.editarCurso),
    path('eliminarCurso/<int:id>/', views.eliminarCurso),

    # Certificados
    path('listarCertificados/', views.listarCertificados),
    path('editarCertificado/<int:id>/', views.editarCertificado),
    path('eliminarCertificado/<int:id>/', views.eliminarCertificado),

    path('crearTecnico/', views.crearTecnico),
    path('crearCurso/', views.crearCurso),
    path('crearCertificado/', views.crearCertificado),

    path('descargarCertificado/<int:id>/', views.descargarCertificado),
    path('verCertificado/<int:id>/', views.verCertificadoPublico),
]