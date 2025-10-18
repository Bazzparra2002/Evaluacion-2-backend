from django.shortcuts import render
from .models import Producto, Categoria

#lista productos
def lista_productos(request):
    #crear conetex vacio (diccionario)
    context = {}
    productos = Producto.objects.all()
    context['productos'] = productos
    #traemos datos
    #modelo.objto.accion
    return render(request,"main.html",context)

#detalle individual
def detalle_producto(request,id):
    context = {}
    producto = Producto.objects.get(id=id)
    context['producto'] = producto    
    #Buscar producto
    return render(request,"detalle_producto.html",context)

#productos filtrados
def categoria_producto(request, categoria):
    context = {}
    productos_categoria = Producto.objects.filter(categoria__nombre=categoria)
    context['productos'] = productos_categoria
    #context['nombre_categoria'] = categoria
    return render(request, "categoria.html", context)

def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, "lista_categorias.html", {"categorias": categorias})
