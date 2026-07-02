from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import tecnico, cursos, certificados


def index(request):
    return render(request, "index.html")


# ==========================
# TÉCNICOS
# ==========================

def listarTecnicos(request):
    tecnicos = tecnico.objects.all()
    return render(request, "listarTecnicos.html", {"tecnicos": tecnicos})


def crearTecnico(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        apellido = request.POST.get("apellido", "").strip()
        correo = request.POST.get("correo", "").strip()
        telefono = request.POST.get("telefono", "").strip()
        especialidad = request.POST.get("especialidad", "").strip()
        imagen = request.FILES.get("imagen")           # <-- Nuevo

        errores = []
        if not nombre:
            errores.append("El nombre es obligatorio.")
        if not apellido:
            errores.append("El apellido es obligatorio.")
        if not correo:
            errores.append("El correo es obligatorio.")
        if not telefono:
            errores.append("El teléfono es obligatorio.")
        if not especialidad:
            errores.append("La especialidad es obligatoria.")

        if errores:
            for error in errores:
                messages.error(request, error)
            return render(request, "crearTecnico.html", {
                "datos": request.POST
            })
        else:
            nuevo = tecnico.objects.create(
                nombre=nombre,
                apellido=apellido,
                correo=correo,
                telefono=telefono,
                especialidad=especialidad
            )
            if imagen:                                 # <-- Guardar imagen solo si se subió
                nuevo.imagen = imagen
                nuevo.save()
            messages.success(request, "Técnico registrado correctamente.")
            return redirect("/listarTecnicos/")

    return render(request, "crearTecnico.html")


def editarTecnico(request, id):
    tecnicoEditar = get_object_or_404(tecnico, pk=id)

    if request.method == "POST":

        tecnicoEditar.nombre = request.POST.get("nombre", "").strip()
        tecnicoEditar.apellido = request.POST.get("apellido", "").strip()
        tecnicoEditar.correo = request.POST.get("correo", "").strip()
        tecnicoEditar.telefono = request.POST.get("telefono", "").strip()
        tecnicoEditar.especialidad = request.POST.get("especialidad", "").strip()

        if request.FILES.get("imagen"):
            tecnicoEditar.imagen = request.FILES["imagen"]

        if not tecnicoEditar.nombre:
            messages.error(request, "El nombre es obligatorio.")
        elif not tecnicoEditar.apellido:
            messages.error(request, "El apellido es obligatorio.")
        elif not tecnicoEditar.correo:
            messages.error(request, "El correo es obligatorio.")
        elif not tecnicoEditar.telefono:
            messages.error(request, "El teléfono es obligatorio.")
        elif not tecnicoEditar.especialidad:
            messages.error(request, "La especialidad es obligatoria.")
        else:
            tecnicoEditar.save()
            messages.success(request, "Técnico actualizado correctamente.")
            return redirect("/listarTecnicos/")

    return render(request, "editarTecnico.html", {
        "tecnico": tecnicoEditar
    })


def eliminarTecnico(request, id):
    # Buscar el técnico
    t = get_object_or_404(tecnico, pk=id)

    # Eliminar la imagen del directorio media si existe
    if t.imagen:
        t.imagen.delete(save=False)

    # Eliminar el registro de la base de datos
    t.delete()

    # Mensaje de confirmación
    messages.success(request, "Técnico eliminado correctamente.")

    # Redireccionar al listado
    return redirect("/listarTecnicos/")

# ==========================
# CURSOS (sin cambios)
# ==========================

def listarCursos(request):
    cursos_list = cursos.objects.select_related("tecnico").all()
    return render(request, "listarCursos.html", {"cursos": cursos_list})


def crearCurso(request):
    tecnicos = tecnico.objects.all()
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        descripcion = request.POST.get("descripcion", "").strip()
        duracion = request.POST.get("duracion", "").strip()
        fecha_inicio = request.POST.get("fecha_inicio", "")
        fecha_fin = request.POST.get("fecha_fin", "")
        tecnico_id = request.POST.get("tecnico", "")

        errores = []
        if not nombre:
            errores.append("El nombre del curso es obligatorio.")
        if not descripcion:
            errores.append("La descripción es obligatoria.")
        if not duracion or not duracion.isdigit() or int(duracion) <= 0:
            errores.append("La duración debe ser un número positivo.")
        if not fecha_inicio:
            errores.append("La fecha de inicio es obligatoria.")
        if not fecha_fin:
            errores.append("La fecha de fin es obligatoria.")
        if not tecnico_id:
            errores.append("Debe seleccionar un técnico.")

        if not errores:
            try:
                tecnico_obj = tecnico.objects.get(id=int(tecnico_id))
                cursos.objects.create(
                    nombre=nombre,
                    descripcion=descripcion,
                    duracion=int(duracion),
                    fecha_inicio=fecha_inicio,
                    fecha_fin=fecha_fin,
                    tecnico=tecnico_obj
                )
                messages.success(request, "Curso registrado correctamente.")
                return redirect("/listarCursos/")
            except tecnico.DoesNotExist:
                errores.append("El técnico seleccionado no existe.")
            except Exception as e:
                errores.append(f"Error al guardar el curso: {str(e)}")

        for error in errores:
            messages.error(request, error)
        return render(request, "crearCurso.html", {
            "tecnicos": tecnicos,
            "datos": request.POST
        })

    return render(request, "crearCurso.html", {"tecnicos": tecnicos})


def editarCurso(request, id):
    curso = get_object_or_404(cursos, id=id)
    tecnicos = tecnico.objects.all()
    if request.method == "POST":
        curso.nombre = request.POST.get("nombre", "").strip()
        curso.descripcion = request.POST.get("descripcion", "").strip()
        curso.duracion = request.POST.get("duracion", "").strip()
        curso.fecha_inicio = request.POST.get("fecha_inicio", "")
        curso.fecha_fin = request.POST.get("fecha_fin", "")
        tecnico_id = request.POST.get("tecnico", "")

        errores = []
        if not curso.nombre:
            errores.append("El nombre del curso es obligatorio.")
        if not curso.descripcion:
            errores.append("La descripción es obligatoria.")
        if not curso.duracion or not str(curso.duracion).isdigit() or int(curso.duracion) <= 0:
            errores.append("La duración debe ser un número positivo.")
        if not curso.fecha_inicio:
            errores.append("La fecha de inicio es obligatoria.")
        if not curso.fecha_fin:
            errores.append("La fecha de fin es obligatoria.")
        if not tecnico_id:
            errores.append("Debe seleccionar un técnico.")

        if not errores:
            try:
                curso.tecnico = tecnico.objects.get(id=int(tecnico_id))
                curso.save()
                messages.success(request, "Curso actualizado correctamente.")
                return redirect("/listarCursos/")
            except tecnico.DoesNotExist:
                errores.append("El técnico seleccionado no existe.")
            except Exception as e:
                errores.append(f"Error al actualizar: {str(e)}")

        for error in errores:
            messages.error(request, error)
        return render(request, "editarCurso.html", {
            "curso": curso,
            "tecnicos": tecnicos
        })

    return render(request, "editarCurso.html", {"curso": curso, "tecnicos": tecnicos})


def eliminarCurso(request, id):
    curso = get_object_or_404(cursos, id=id)
    curso.delete()
    messages.success(request, "Curso eliminado correctamente.")
    return redirect("/listarCursos/")


# ==========================
# CERTIFICADOS (sin cambios)
# ==========================

def listarCertificados(request):
    certificados_list = certificados.objects.select_related("tecnico").all()
    return render(request, "listarCertificados.html", {"certificados": certificados_list})


def crearCertificado(request):
    tecnicos = tecnico.objects.all()
    if request.method == "POST":
        nombre = request.POST.get("nombre", "").strip()
        descripcion = request.POST.get("descripcion", "").strip()
        fecha_emision = request.POST.get("fecha_emision", "")
        fecha_vencimiento = request.POST.get("fecha_vencimiento", "")
        tecnico_id = request.POST.get("tecnico", "")

        errores = []
        if not nombre:
            errores.append("El nombre del certificado es obligatorio.")
        if not descripcion:
            errores.append("La descripción es obligatoria.")
        if not fecha_emision:
            errores.append("La fecha de emisión es obligatoria.")
        if not fecha_vencimiento:
            errores.append("La fecha de vencimiento es obligatoria.")
        if not tecnico_id:
            errores.append("Debe seleccionar un técnico.")

        if not errores:
            try:
                tecnico_obj = tecnico.objects.get(id=int(tecnico_id))
                certificados.objects.create(
                    nombre=nombre,
                    descripcion=descripcion,
                    fecha_emision=fecha_emision,
                    fecha_vencimiento=fecha_vencimiento,
                    tecnico=tecnico_obj
                )
                messages.success(request, "Certificado registrado correctamente.")
                return redirect("/listarCertificados/")
            except tecnico.DoesNotExist:
                errores.append("El técnico seleccionado no existe.")
            except Exception as e:
                errores.append(f"Error al guardar: {str(e)}")

        for error in errores:
            messages.error(request, error)
        return render(request, "crearCertificado.html", {
            "tecnicos": tecnicos,
            "datos": request.POST
        })

    return render(request, "crearCertificado.html", {"tecnicos": tecnicos})


def editarCertificado(request, id):
    cert = get_object_or_404(certificados, id=id)
    tecnicos = tecnico.objects.all()

    if request.method == "POST":
        cert.nombre = request.POST.get("nombre", "").strip()
        cert.descripcion = request.POST.get("descripcion", "").strip()
        cert.fecha_emision = request.POST.get("fecha_emision", "")
        cert.fecha_vencimiento = request.POST.get("fecha_vencimiento", "")
        tecnico_id = request.POST.get("tecnico", "")

        errores = []

        if not cert.nombre:
            errores.append("El nombre es obligatorio.")

        if not cert.descripcion:
            errores.append("La descripción es obligatoria.")

        if not cert.fecha_emision:
            errores.append("La fecha de emisión es obligatoria.")

        if not cert.fecha_vencimiento:
            errores.append("La fecha de vencimiento es obligatoria.")

        if not tecnico_id:
            errores.append("Debe seleccionar un técnico.")

        if not errores:
            try:
                cert.tecnico = tecnico.objects.get(id=tecnico_id)
                cert.save()

                messages.success(request, "Certificado actualizado correctamente.")

                return redirect("/listarCertificados/")

            except tecnico.DoesNotExist:
                errores.append("El técnico seleccionado no existe.")

            except Exception as e:
                errores.append(f"Error al actualizar: {e}")

        for error in errores:
            messages.error(request, error)

        return render(request, "editarCertificado.html", {
            "certificado": cert,
            "tecnicos": tecnicos
        })

    return render(request, "editarCertificado.html", {
        "certificado": cert,
        "tecnicos": tecnicos
    })

def eliminarCertificado(request, id):
    cert = get_object_or_404(certificados, id=id)
    cert.delete()
    messages.success(request, "Certificado eliminado correctamente.")
    return redirect("/listarCertificados/")


def descargarCertificado(request, id):
    # Lógica de descarga, si es necesario
    return render(request, "descargar.html", {"id_certificado": id})


def verCertificadoPublico(request, id):
    cert = get_object_or_404(certificados, id=id)
    return render(request, "descargar.html", {"certificado": cert})