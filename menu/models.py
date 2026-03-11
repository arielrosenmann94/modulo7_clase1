from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'menu_categoria'

    def __str__(self):
        return self.nombre

class Alergeno(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'menu_alergeno'

    def __str__(self):
        return self.nombre

class Ingrediente(models.Model):
    nombre = models.CharField(max_length=100)
    alergenos = models.ManyToManyField(Alergeno, blank=True)

    class Meta:
        managed = False
        db_table = 'menu_ingrediente'

    def __str__(self):
        return self.nombre

class Plato(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    tiempo_preparacion = models.IntegerField()
    disponible = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    ingredientes = models.ManyToManyField(Ingrediente, blank=True)

    class Meta:
        managed = False
        db_table = 'menu_plato'

    def __str__(self):
        return self.nombre
