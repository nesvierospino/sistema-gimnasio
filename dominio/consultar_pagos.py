from datos.conexion import conectar

con = conectar()
cursor = con.cursor()

cursor.execute("SELECT * FROM Pagos")

print("\n=== PAGOS REGISTRADOS ===")

for fila in cursor:
    print(f"ID Pago: {fila.id_pago}")
    print(f"ID Usuario: {fila.id_usuario}")
    print(f"Valor: ${fila.valor}")
    print(f"Fecha: {fila.fecha_pago}")
    print("-" * 30)

con.close()