from django.db import models

# Create your models here.
class tecnico(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    especialidad = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='tecnicos/', null=True, blank=True)  # <-- nuevo campo

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class cursos (models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    duracion = models.IntegerField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    tecnico = models.ForeignKey(tecnico, on_delete=models.CASCADE)  

    def __str__(self):
        return self.nombre

class certificados (models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_emision = models.DateField()
    fecha_vencimiento = models.DateField()
    tecnico = models.ForeignKey(tecnico, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.nombre
