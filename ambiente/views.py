from django.shortcuts import render, redirect, get_object_or_404
from .models import tecnico, cursos, certificados

def index(request):
    return render(request, "index.html")
# ==========================
# TECNICOS
# ==========================

def listarTecnicos(request):
    tecnicos = tecnico.objects.all()
    return render(request, "listarTecnicos.html", {
        "tecnicos": tecnicos
    })


def editarTecnico(request, id):
    tecnicoEditar = get_object_or_404(tecnico, id=id)

    if request.method == "POST":
        tecnicoEditar.nombre = request.POST["nombre"]
        tecnicoEditar.apellido = request.POST["apellido"]
        tecnicoEditar.correo = request.POST["correo"]
        tecnicoEditar.telefono = request.POST["telefono"]
        tecnicoEditar.especialidad = request.POST["especialidad"]
        tecnicoEditar.save()

        return redirect('/listarTecnicos/')

    return render(request, "editarTecnico.html", {
        "tecnico": tecnicoEditar
    })


def eliminarTecnico(request, id):
    tecnicoEliminar = get_object_or_404(tecnico, id=id)
    tecnicoEliminar.delete()
    return redirect('/listarTecnicos/')


# ==========================
# CURSOS
# ==========================

def listarCursos(request):
    listaCursos = cursos.objects.all()

    return render(request, "listarCursos.html", {
        "cursos": listaCursos
    })


def editarCurso(request, id):
    cursoEditar = get_object_or_404(cursos, id=id)
    tecnicos = tecnico.objects.all()

    if request.method == "POST":
        cursoEditar.nombre = request.POST["nombre"]
        cursoEditar.descripcion = request.POST["descripcion"]
        cursoEditar.duracion = request.POST["duracion"]
        cursoEditar.fecha_inicio = request.POST["fecha_inicio"]
        cursoEditar.fecha_fin = request.POST["fecha_fin"]
        cursoEditar.tecnico = tecnico.objects.get(id=request.POST["tecnico"])
        cursoEditar.save()

        return redirect('/listarCursos/')

    return render(request, "editarCurso.html", {
        "curso": cursoEditar,
        "tecnicos": tecnicos
    })


def eliminarCurso(request, id):
    cursoEliminar = get_object_or_404(cursos, id=id)
    cursoEliminar.delete()
    return redirect('/listarCursos/')


# ==========================
# CERTIFICADOS
# ==========================

def listarCertificados(request):
    listaCertificados = certificados.objects.all()

    return render(request, "listarCertificados.html", {
        "certificados": listaCertificados
    })


def editarCertificado(request, id):
    certificadoEditar = get_object_or_404(certificados, id=id)
    tecnicos = tecnico.objects.all()

    if request.method == "POST":
        certificadoEditar.nombre = request.POST["nombre"]
        certificadoEditar.descripcion = request.POST["descripcion"]
        certificadoEditar.fecha_emision = request.POST["fecha_emision"]
        certificadoEditar.fecha_vencimiento = request.POST["fecha_vencimiento"]
        certificadoEditar.tecnico = tecnico.objects.get(id=request.POST["tecnico"])
        certificadoEditar.save()

        return redirect('/listarCertificados/')

    return render(request, "editarCertificado.html", {
        "certificado": certificadoEditar,
        "tecnicos": tecnicos
    })


def eliminarCertificado(request, id):
    certificadoEliminar = get_object_or_404(certificados, id=id)
    certificadoEliminar.delete()
    return redirect('/listarCertificados/')


# ==========================
# CREAR TÉCNICO
# ==========================
def crearTecnico(request):

    if request.method == "POST":
        tecnico.objects.create(
            nombre=request.POST["nombre"],
            apellido=request.POST["apellido"],
            correo=request.POST["correo"],
            telefono=request.POST["telefono"],
            especialidad=request.POST["especialidad"]
        )

        return redirect('/listarTecnicos/')

    return render(request, "crearTecnico.html")


# ==========================
# CREAR CURSO
# ==========================
def crearCurso(request):

    tecnicos = tecnico.objects.all()

    if request.method == "POST":

        tecnicoSeleccionado = tecnico.objects.get(id=request.POST["tecnico"])

        cursos.objects.create(
            nombre=request.POST["nombre"],
            descripcion=request.POST["descripcion"],
            duracion=request.POST["duracion"],
            fecha_inicio=request.POST["fecha_inicio"],
            fecha_fin=request.POST["fecha_fin"],
            tecnico=tecnicoSeleccionado
        )

        return redirect('/listarCursos/')

    return render(request, "crearCurso.html", {
        "tecnicos": tecnicos
    })


# ==========================
# CREAR CERTIFICADO
# ==========================
def crearCertificado(request):

    tecnicos = tecnico.objects.all()

    if request.method == "POST":

        tecnicoSeleccionado = tecnico.objects.get(id=request.POST["tecnico"])

        certificados.objects.create(
            nombre=request.POST["nombre"],
            descripcion=request.POST["descripcion"],
            fecha_emision=request.POST["fecha_emision"],
            fecha_vencimiento=request.POST["fecha_vencimiento"],
            tecnico=tecnicoSeleccionado
        )

        return redirect('/listarCertificados/')

    return render(request, "crearCertificado.html", {
        "tecnicos": tecnicos
    })

def descargarCertificado(request, id):
    return render(request, "descargar.html", {
        "id_certificado": id
    })

def verCertificadoPublico(request, id):
    cert = get_object_or_404(certificados, id=id)

    return render(request, "descargar.html", {
        "certificado": cert
    })