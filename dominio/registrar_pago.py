from datos.conexion import conectar

id_usuario = int(input("ID del usuario: "))
valor = float(input("Valor del pago: "))

con = conectar()
cursor = con.cursor()

sql = f"""
INSERT INTO Pagos(id_usuario, valor, fecha_pago)
VALUES ({id_usuario}, {valor}, GETDATE())
"""

cursor.execute(sql)

con.commit()
con.close()

print("Pago registrado correctamente")