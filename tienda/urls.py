from django.urls import path
from . import views


urlpatterns =[
    path('',views.lista_productos, name="main"),
    path('<int:id>',views.detalle_producto, name="detalle"),
    path('categoria/', views.lista_categorias, name="lista_categorias"),    
    path('categoria/<str:categoria>/', views.categoria_producto, name="categoria"),

]