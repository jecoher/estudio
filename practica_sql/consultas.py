from coneccion import conectar

def buscar_producto_por_nombre():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT productos.idproducto, productos.nombre_producto, prodcutos.stock, categorias.id_categoria 
    FROM productos
    INNER JOIN categorias
    ON productos.id_categoria_asociada = categorias.id_categoria
    ''')
    encontrado = cursor.fetchall()
    if len(encontrado) == 0:
        print('No encontrado!')
        return False
    else:
        return encontrado