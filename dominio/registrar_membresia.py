from datos.conexion import conectar
from datetime import datetime, timedelta

id_usuario = int(input("ID del usuario: "))
tipo = input("Tipo de membresia (Mensual, Trimestral, Anual): ")

fecha_inicio = datetime.now()

if tipo.lower() == "mensual":
    fecha_fin = fecha_inicio + timedelta(days=30)

elif tipo.lower() == "trimestral":
    fecha_fin = fecha_inicio + timedelta(days=90)

elif tipo.lower() == "anual":
    fecha_fin = fecha_inicio + timedelta(days=365)

else:
    print("Tipo de membresía no válido")
    exit()

con = conectar()
cursor = con.cursor()

sql = f"""
INSERT INTO Membresias
(id_usuario, tipo, fecha_inicio, fecha_fin, estado)
VALUES (
{id_usuario},
'{tipo}',
'{fecha_inicio.date()}',
'{fecha_fin.date()}',
'Activa'
)
"""

cursor.execute(sql)

con.commit()
con.close()

print(" Membresia registrada correctamente")
print("Vence el:", fecha_fin.date())