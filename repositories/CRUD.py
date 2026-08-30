from repositories.conexion import get_connection

def ver_lotes():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM lotes")
    resultados = cursor.fetchall() 
    cursor.close()
    conn.close()
    return resultados

def crear_lote(nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO lotes (nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad) VALUES (%s, %s, %s, %s, %s)",
                   (nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad))
    conn.commit()
    cursor.close()
    conn.close()

def actualizar_lote(id, nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE lotes SET nombre_producto = %s, forma_farmaceutica = %s, numero_lote = %s, tamaño_lote = %s, estado_calidad = %s WHERE id = %s",
                   (nombre_producto, forma_farmaceutica, numero_lote, tamaño_lote, estado_calidad, id))
    conn.commit()
    cursor.close()
    conn.close()

def eliminar_lote(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM lotes WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()