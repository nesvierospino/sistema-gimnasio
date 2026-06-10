from datos.conexion import conectar
from datetime import date, datetime

con = conectar()
cursor = con.cursor()

cursor.execute("SELECT * FROM Membresias")

print("\n=== VALIDACION DE MEMBRESIAS ===")

for fila in cursor:

    fecha_fin = datetime.strptime(
        str(fila.fecha_fin),
        "%Y-%m-%d"
    ).date()

    if fecha_fin < date.today():
        estado = "VENCIDA"
    else:
        estado = "ACTIVA"

    print(f"Usuario: {fila.id_usuario}")
    print(f"Tipo: {fila.tipo}")
    print(f"Vence: {fecha_fin}")
    print(f"Estado: {estado}")
    print("-----------------------")

con.close()