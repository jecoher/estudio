from coneccion import conectar
from consultas import buscar_producto_por_nombre,ver_lista_productos, ver_productos_asociados_a_categorias, ver_categorias_asociadas_a_productos, listar_stock_ordenado, buscar_prodcuto_por_id
from datos import ingresar_categorias, ingresar_productos
from estructura import crear_tablas
from modificaciones import actualizar, eliminar_producto

# ingresar_productos('cemento', 100, 1)
# ingresar_productos('arena', 250, 1)
# ingresar_productos('cal', 80, 1)
# ingresar_productos('martillo', 20, 2)

# print(buscar_producto_por_nombre('ill'))
# print(ver_lista_productos())
# print(ver_categorias_de_productos())
# print(ver_categorias_asociadas_a_productos())
# print(listar_stock_ordenado())
# print(buscar_prodcuto_por_id(2))
# actualizar(1,'cemento', 250, 1)
eliminar_producto(3)
print(ver_lista_productos())