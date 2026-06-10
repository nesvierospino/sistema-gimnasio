from datos.conexion import conectar

con = conectar()
cursor = con.cursor()

cursor.execute("SELECT * FROM Usuario")

print("\n=== LISTA DE USUARIOS ===")

for fila in cursor:
    print(f"ID: {fila.id_usuario}")
    print(f"Nombre: {fila.nombre}")
    print(f"Teléfono: {fila.telefono}")
    print(f"Correo: {fila.correo}")
    print("-" * 30)

con.close()