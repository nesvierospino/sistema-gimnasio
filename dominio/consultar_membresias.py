from datos.conexion import conectar

con = conectar()
cursor = con.cursor()

cursor.execute("SELECT * FROM Membresias")

print("\n=== MEMBRESIAS REGISTRADAS ===")

for fila in cursor:
    print("ID Membresia:", fila.id_membresia)
    print("ID Usuario:", fila.id_usuario)
    print("Tipo:", fila.tipo)
    print("Fecha Inicio:", fila.fecha_inicio)
    print("Fecha Fin:", fila.fecha_fin)
    print("Estado:", fila.estado)
    print("------------------------")

con.close()