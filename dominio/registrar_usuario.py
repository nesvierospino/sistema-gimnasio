from datos.conexion import conectar

nombre = input("Ingrese el nombre: ")
telefono = input("Ingrese el teléfono: ")
correo = input("Ingrese el correo: ")

con = conectar()
cursor = con.cursor()

cursor.execute(
    "INSERT INTO Usuario(nombre, telefono, correo) VALUES (?, ?, ?)",
    nombre, telefono, correo
)

con.commit()
con.close()

print("✅ Usuario registrado correctamente")