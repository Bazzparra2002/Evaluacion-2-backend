from django.db import models

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre  
    
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(max_length=1000)
    precio = models.PositiveIntegerField()
    imagen = models.CharField(max_length=500)
    stock = models.CharField(max_length=100, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, null=True) #protect evita que se elimine la cat si tiene prod
    
    def __str__(self):
        return self.nombre
    
