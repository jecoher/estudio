from coneccion import coneccion

def crear_tablas(instruccion):
    '''
    True -> crea coneccion exitosamente
    '''
    conn, cursor = coneccion()
    cursor.execute(instruccion)
    return True