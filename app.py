import sqlite3

def conectar(file='basedatos.db'):
    conn = sqlite3.connect(file)
    cursor = conn.cursor()
    return conn, cursor


def crear_tablas(instruccion):
    conn, cursor = conectar()
    cursor.execute(instruccion)
    print('tabla creada con exito!')
    conn.commit()

#REPRODUCCION
def listar(lista):
    for p in lista:
        print(f'ID: {p[0]} | NOMRBE: {p[1]} | stock: {p[2]} | ')

def ver_prod():
    conn, cursor = conectar()
    cursor.execute('''
        SELECT * FROM productos
    ''')
    todos = cursor.fetchall()
    if todos:
        listar(todos)
    else:
        return False

def listar_ordenados_stock():
    conn, cursor = conectar()
    cursor.execute('''
        SELECT * FROM productos 
        ORDER BY stock DESC LIMIT 3
    ''')
    ordenado = cursor.fetchall()
    return ordenado

#CRUD
def ingresar_categorias(nombre_cat):
    conn, cursor = conectar()
    cursor.execute('INSERT INTO categorias VALUES ?', (nombre_cat,))
    conn.commit()
    print('categoria adicionada con exito!')

def ver_categorias():
    conn, cursor = conectar()
    cursor.execute('''
    SELECT * FROM categorias
    ''')
    categ = cursor.fetchall()
    if categ:
        return categ
    else:
        return False

def ingresar_datos(producto, stock, id_categoria):
    conn, cursor = conectar()
    cursor.execute('''
        INSERT INTO productos (nombre, stock, id_categoria)
        VALUES (?,?,?)
    ''', (producto, stock, id_categoria))
    conn.commit()
    print('adicionado con exito!')

def buscar_por_nombre(nombre):
    conn, cursor = conectar()
    cursor.execute('''
        SELECT * FROM productos
        WHERE nombre LIKE ?
    ''', (f'%{nombre}%',))
    encontrado = cursor.fetchall()
    if encontrado:
        return encontrado
    else:
        return []

def actualizar(id_prod, nuevo_nombre, nuevo_stock):
    conn, cursor = conectar()
    cursor.execute('''
        UPDATE productos
        SET nombre = ? , stock = ?
        WHERE id = ? 
    ''', (nuevo_nombre, nuevo_stock, id_prod))
    conn.commit()
    print(f'{cursor.rowcount} cambios')
    if cursor.rowcount > 0:
        print('Actualizado con exito!')

def eliminar(id_prod):
    conn, cursor = conectar()
    cursor.execute('''
        DELETE FROM productos
        WHERE id = ?
    ''', (id_prod,))
    cambios = cursor.rowcount
    if cambios > 0:
        conn.commit()
        print(f'producto con id: {id_prod} elimnado con exito!')
    else:
        print('id no encontrado!')

###############################################################################################################

def menu():
    opc = int(input('''
[1] AGREGAR
[2] ACTUALIZAR
[3] BUSCAR POR NOMBRE
[4] LISTAR POR STOCK MAYOR
[5] VER
[6] ELIMINAR
[7] ADICIONAR CATEGORIA
[0] SALIR
: '''))
    if isinstance(opc, int) and opc <= 7 and opc >= 0:
        return opc
    else:
        print('opcion invalida')
        return False

def organizador():
    opc_menu = menu()
    if opc_menu:
        if opc_menu == 1:
            lista_categorias_registradas = ver_categorias()
            if lista_categorias_registradas:
                print(f'ID: {id_categoria} | {nombre_categoria}' for id_categoria, nombre_categoria in lista_categorias_registradas)
            else:
                print('Sin categorias registradas')
            prod = input('Nombre producto: ').strip() .upper()
            stock = int(input('stock producto: '))
            id_para_categoria = int(input('ID categoria: '))
            ingresar_datos(prod, stock, id_para_categoria)

        if opc_menu == 2:
            id_prod = int(input('id actualizar: '))
            nuevo_nombre = input('nuevo nombre: ').strip() .upper()
            nuevo_stock = int(input('Nuevo stock'))
            actualizar(id_prod, nuevo_nombre, nuevo_stock)
        if opc_menu == 3:
            nomb_bus = input('nombre para buscar: ').strip() .upper()
            enc = buscar_por_nombre(nomb_bus)
            if len(enc) > 0:
                listar(enc)
            else:
                print('no encontrado!')
        if opc_menu == 4:
            ord=listar_ordenados_stock()
            listar(ord)
        if opc_menu == 5:
            prod = ver_prod()
            if prod:
                ver_prod()
            else:
                print('Sin producto registrados!')
        if opc_menu == 6:
            id_eli = int(input('id eliminar: '))
            eliminar(id_eli)
        if opc_menu == 7:
            lista_categorias_registradas = ver_categorias()
            if lista_categorias_registradas:
                print(f'ID: {id_categoria} | {nombre_categoria}' for id_categoria, nombre_categoria in lista_categorias_registradas)
            else:
                print('Sin categorias registradas')
            nombre_cat =  input('Igrese nombre categoria: ').strip() .upper()
            ingresar_categorias(nombre_cat)
           
while True:
    if organizador() == 0:
        print('Saleindo sistema!')
        break

