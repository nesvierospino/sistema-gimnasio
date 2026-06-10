from datos.conexion import conectar

try:
    con = conectar()
    print("Conexión exitosa con SQL SERVER")
    con.close()
except Exception as e:
    print("Error al conectar con SQL SERVER:", e)