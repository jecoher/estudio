from coneccion import conectar
from consultas import buscar_producto_por_nombre
from datos import ingresar_categorias, ingresar_productos
from estructura import crear_tablas

ingresar_productos('cemento', 100, 1)
ingresar_productos('arena', 250, 1)
ingresar_productos('cal', 80, 1)
ingresar_productos('martillo', 20, 2)

