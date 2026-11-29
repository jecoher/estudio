import sqlite3

def conectar(file='basedatos.db'):
    conn = sqlite3.connect(file)
    cursor = conn.cursor()
    return conn, cursor

def crear_tablas():
    conn, cursor = conectar()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            stock INTEGER NOT NULL
        )
    ''')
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
    listar(todos)

def listar_ordenados_stock():
    conn, cursor = conectar()
    cursor.execute('''
        SELECT * FROM productos 
        ORDER BY stock DESC LIMIT 3
    ''')
    ordenado = cursor.fetchall()
    return ordenado

#CRUD
def ingresar_datos(producto, stock):
    conn, cursor = conectar()
    cursor.execute('''
        INSERT INTO productos (nombre, stock)
        VALUES (?,?)
    ''', (producto, stock))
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
[7] SALIR
: '''))
    if isinstance(opc, int) and opc <= 7 and opc > 0:
        return opc
    else:
        print('opcion invalida')
        return False

def organizador():
    opc_menu = menu()
    if opc_menu:
        if opc_menu == 1:
            prod = input('Nombre producto: ')
            stock = int(input('stock producto: '))
            ingresar_datos(prod, stock)
        if opc_menu == 2:
            id_prod = int(input('id actualizar: '))
            nuevo_nombre = input('nuevo nombre: ')
            nuevo_stock = int(input('Nuevo stock'))
            actualizar(id_prod, nuevo_nombre, nuevo_stock)
        if opc_menu == 3:
            nomb_bus = input('nombre para buscar: ')
            enc = buscar_por_nombre(nomb_bus)
            if len(enc) > 0:
                listar(enc)
            else:
                print('no enconrado!')
        if opc_menu == 4:
            ord=listar_ordenados_stock()
            listar(ord)
        if opc_menu == 5:
            ver_prod()
        if opc_menu == 6:
            id_eli = int(input('id eliminar: '))
            eliminar(id_eli)
        if opc_menu == 7:
            return 7

while True:
    if organizador() == 7:
        print('SAleindo sistema!')
        break