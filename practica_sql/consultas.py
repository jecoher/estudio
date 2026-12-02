from coneccion import conectar

def buscar_producto_por_nombre(nombre_producto_buscar):
    conn, cursor = conectar()
    cursor.execute('''
    SELECT productos.id_producto, productos.nombre_producto, productos.stock, categorias.nombre_categoria
    FROM productos
    INNER JOIN categorias ON productos.id_categoria_asociada = categorias.id_categoria
    WHERE productos.nombre_producto LIKE ? 
    ''', (f'%{nombre_producto_buscar}%',))
    encontrado = cursor.fetchall()
    cursor.close()
    conn.close()
    if not encontrado:
        print('No encontrado!')
        return False
    return encontrado

def buscar_prodcuto_por_id(id_producto_buscar):
    conn, cursor = conectar()
    cursor.execute('''
    SELECT id_producto, nombre_producto, stock, id_categoria_asociada FROM productos
    WHERE id_producto = ?
    ''', (id_producto_buscar,))
    encontrado = cursor.fetchone()
    cursor.close()
    conn.close()
    if not encontrado:
        print('ID no encontrado!')
        return False
    return encontrado

def ver_lista_productos():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT productos.id_producto, productos.nombre_producto, productos.stock, categorias.nombre_categoria
    FROM productos
    INNER JOIN categorias ON productos.id_categoria_asociada = categorias.id_categoria
    ''')
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    if not todos:
        print('Sin productos registrados!')
        return False
    return todos

def ver_productos_asociados_a_categorias():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT categorias.nombre_categoria, productos.nombre_producto
    FROM categorias
    LEFT JOIN productos ON categorias.id_categoria = productos.id_categoria_asociada
    ''')
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    if not todos:
        print('categorias no asociadas')
        return False
    return todos

def ver_categorias_asociadas_a_productos():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT productos.nombre_producto, categorias.nombre_categoria
    FROM categorias
    RIGHT JOIN productos ON  categorias.id_categoria  = productos.id_categoria_asociada 
    ''')
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    if not todos:
        print('categorias no asociadas')
        return False
    return todos

def listar_stock_ordenado():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT productos.id_producto, productos.nombre_producto, productos.stock, categorias.nombre_categoria
    FROM productos
    INNER JOIN categorias ON productos.id_categoria_asociada = categorias.id_categoria
    ORDER BY productos.stock DESC
    ''')
    todos = cursor.fetchall()
    cursor.close()
    conn.close()
    if not todos:
        print('categorias no asociadas')
        return False
    return todos