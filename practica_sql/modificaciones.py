from coneccion import conectar
from consultas import buscar_prodcuto_por_id

def actualizar(id_producto, nuevo_nombre_producto, nuevo_stock, nuevo_id_categoria_asociada):
    nuevo_nombre_producto = nuevo_nombre_producto.strip().upper()
    conn, cursor = conectar()
    cursor.execute('''
    UPDATE productos
    SET nombre_producto = ?, stock = ? , id_categoria_asociada = ?
    WHERE id_producto = ?
    ''', (nuevo_nombre_producto, nuevo_stock, nuevo_id_categoria_asociada, id_producto))
    if cursor.rowcount > 0:
        conn.commit()
        cursor.close()
        conn.close()
        print('Producto actualizado con exito!')
        return True
    else:
        cursor.close()
        conn.close()
        print("Producto no encontrado")
        return False

def eliminar_producto(id_producto_eliminar):
    encontrado = buscar_prodcuto_por_id(id_producto_eliminar)
    if not encontrado:
        print("Producto no encontrado")
        return False
    conn, cursor = conectar()
    cursor.execute('''
    DELETE FROM productos
    WHERE id_producto = ?
    ''', (id_producto_eliminar,))
    if cursor.rowcount > 0:
        conn.commit()
        print(f'Producto {encontrado[1]} eliminado con exito!')
        resultado = True
    else:
        print("No se pudo eliminar el producto")
        resultado = False
    cursor.close()
    conn.close()
    return resultado


        

