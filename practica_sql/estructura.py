from coneccion import conectar

def crear_tablas():
    '''
    True -> crea coneccion exitosamente
    '''
    conn, cursor = conectar()
    cursor.executescript('''
    CREATE TABLE IF NOT EXISTS categorias (
        id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre_categoria TEXT NOT NULL UNIQUE
    );
    CREATE TABLE IF NOT EXISTS productos (
        id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre_producto TEXT NOT NULL UNIQUE,
        stock INTEGER NOT NULL,
        id_categoria_asociada INTEGER NOT NULL,

        FOREIGN KEY (id_categoria_asociada)
        REFERENCES categorias(id_categoria)
        )
    ''')
    cursor.close()
    conn.close()
    print('Tabla creada exitosamente!')
    return True

    