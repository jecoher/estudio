Qué responsabilidad tendrá cada archivo:
ARCHIVO:           | QUE DEBE CONTENER:

conexion.py	       | Conexión SQLite, creación del cursor y activación de claves foráneas.
estructura.py	   | Creación de tablas y definición de restricciones.
datos.py	       | Inserciones de categorías y productos.
consultas.py	   | SELECT, WHERE, LIKE, JOIN, ORDER BY, LIMIT.
modificaciones.py  | UPDATE y DELETE.
main.py	           | Ejecutar las operaciones de los demás archivos para probarlas.


Función actual	                Nuevo destino

conectar()	                    conexion.py /
crear_tablas()	                estructura.py /
ingresar_categorias()	        datos.py /
ingresar_datos()                datos.py /
buscar_por_nombre()	            consultas.py
ver_prod()	                    consultas.py
ver_categorias()	            consultas.py
listar_ordenados_stock()	    consultas.py
actualizar()	                modificaciones.py
eliminar()	                    modificaciones.py
listar()	                    Eliminar: era una función de presentación.
organizador()	                Eliminar: era parte del menú.