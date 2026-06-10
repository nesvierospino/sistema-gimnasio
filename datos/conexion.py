import pyodbc

def conectar():
    conexion = pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=DESKTOP-3VGPITV\\SQLNESVIER;'
        'DATABASE=Gimnasio;'
        'Trusted_Connection=yes;'
    )
    return conexion