import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

while True:
    print("\n SISTEMA DE GIMNASIO ")
    print("1. Registrar usuario")
    print("2. Registrar membresia")
    print("3. Consultar membresias")
    print("4. Registrar pago")
    print("5. Validar membresias")
    print("6. Salir")
 

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        exec(open("dominio/registrar_usuario.py").read())

    elif opcion == "2":
        exec(open("dominio/registrar_membresia.py").read())

    elif opcion == "3":
        exec(open("dominio/consultar_membresias.py").read())

    elif opcion == "4":
        exec(open("dominio/registrar_pago.py").read())

    elif opcion == "5":
        exec(open("dominio/validar_membresias.py").read())

    elif opcion == "6":
        break
    else:
        print("Opción no valida.")   