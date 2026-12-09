from django.db import models

# ==========================================
# MODELOS 1: CLÍNICA VETERINARIA
# ==========================================

class Dueno(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return self.nombre

class Veterinario(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Animal(models.Model):
    nombre = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    dueno = models.ForeignKey(Dueno, on_delete=models.CASCADE, related_name="animales")

    def __str__(self):
        return f"{self.nombre} ({self.fecha_nacimiento})"

class Intervencion(models.Model):
    OPCIONES_APTO = [
        ("SI", "Apto"),
        ("NO", "No Apto"),
        ("RE", "En Revisión"),
    ]
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    apto = models.CharField(max_length=2, choices=OPCIONES_APTO, default="SI")
    nivel_riesgo = models.IntegerField()
    fecha_programada = models.DateField()
    fecha_recuperacion = models.DateField()
    completada = models.BooleanField(default=False)
    veterinario = models.ForeignKey(Veterinario, on_delete=models.CASCADE, related_name="intervenciones")
    animales = models.ManyToManyField(Animal, related_name="intervenciones", blank=True)

    def __str__(self):
        return self.nombre


# ==========================================
# MODELOS 2: APLICACIONES MÓVILES
# ==========================================

class UsuarioApp(models.Model):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField()

    def __str__(self):
        return self.username

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class AplicacionMovil(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    fecha_lanzamiento = models.DateField()
    categorias = models.ManyToManyField(Categoria, related_name="aplicaciones", blank=True)

    def __str__(self):
        return f"{self.nombre} (Lanzada: {self.fecha_lanzamiento})"

class Comentario(models.Model):
    PUNTUACIONES = [
        (1, "1 - Muy mala"),
        (2, "2 - Mala"),
        (3, "3 - Regular"),
        (4, "4 - Buena"),
        (5, "5 - Excelente"),
    ]
    titulo = models.CharField(max_length=100, unique=True)
    texto = models.TextField()
    puntuacion = models.IntegerField(choices=PUNTUACIONES, default=5)
    fecha_comentario = models.DateField()
    aplicacion = models.ForeignKey(AplicacionMovil, on_delete=models.CASCADE, related_name="comentarios")
    usuario = models.ForeignKey(UsuarioApp, on_delete=models.CASCADE, related_name="comentarios")

    def __str__(self):
        return f"{self.titulo} - {self.aplicacion.nombre}"