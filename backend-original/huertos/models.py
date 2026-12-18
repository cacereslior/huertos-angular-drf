from django.db import models


class Responsable(models.Model):
    nombre = models.CharField(max_length=80)
    apellido = models.CharField(max_length=80)
    correo = models.EmailField(unique=True)

    class Meta:
        ordering = ["apellido", "nombre"]
        verbose_name = "responsable"
        verbose_name_plural = "responsables"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Huerto(models.Model):
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=150)
    tamano = models.DecimalField(max_digits=8, decimal_places=2, help_text="Tamaño en m²")
    responsable = models.ForeignKey(
        Responsable, on_delete=models.PROTECT, related_name="huertos"
    )

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Cultivo(models.Model):
    ESTADOS = [
        ("sembrado", "Sembrado"),
        ("creciendo", "En crecimiento"),
        ("cosechado", "Cosechado"),
    ]
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=80)
    fecha_siembra = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default="sembrado")
    huerto = models.ForeignKey(Huerto, on_delete=models.CASCADE, related_name="cultivos")

    class Meta:
        ordering = ["-fecha_siembra", "nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.huerto.nombre})"


class Cuidado(models.Model):
    descripcion = models.CharField(max_length=200)
    fecha = models.DateField()
    cultivo = models.ForeignKey(Cultivo, on_delete=models.CASCADE, related_name="cuidados")

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.descripcion} - {self.cultivo.nombre}"


class Cosecha(models.Model):
    fecha = models.DateField()
    cantidad = models.PositiveIntegerField()
    unidad = models.CharField(max_length=30, default="unidades")
    cultivo = models.ForeignKey(Cultivo, on_delete=models.CASCADE, related_name="cosechas")

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.cultivo.nombre}: {self.cantidad} {self.unidad}"
