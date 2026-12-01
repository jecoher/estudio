from estructura import conectar

def ingresar_categorias(nombre_nueva_categoria):
    nombre_corregido = nombre_nueva_categoria.strip().upper()
    conn, cursor = conectar()
    cursor.execute('INSERT INTO categorias (nombre_categoria) VALUES (?)', (nombre_corregido,))
    conn.commit()
    print('Categoria adicionada exitosamente!')
    return True

def ingresar_productos(nombre_nuevo_producto, cantidad_stock, id_categoria_asociado):
    nombre_nuevo_producto = nombre_nuevo_producto.strip().upper()
    conn, cursor = conectar()
    cursor.execute('''
    INSERT INTO productos (nombre_producto, stock, id_categoria_asociada) 
    VALUES (?,?,?)
    ''', (nombre_nuevo_producto,cantidad_stock,id_categoria_asociado))
    conn.commit()
    print('Producto adicionado exitosamente!')
    return True