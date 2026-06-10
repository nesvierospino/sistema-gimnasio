import tkinter as tk
from tkinter import messagebox
import os



def registrar_usuario():
    os.system("python dominio/registrar_usuario.py")

def registrar_membresia():
    os.system("python dominio/registrar_membresia.py")

def consultar_membresias():
    os.system("python dominio/consultar_membresias.py")

def registrar_pago():
    os.system("python dominio/registrar_pago.py")

# Ventana principal
ventana = tk.Tk()
ventana.title("Sistema de Gestion de Gimnasio")
ventana.geometry("600x400")
ventana.resizable(False, False)

# Título
titulo = tk.Label(
    ventana,
    text="SISTEMA DE GESTION DE GIMNASIO",
    font=("Arial", 18, "bold")
)
titulo.pack(pady=20)

# Botones
btn_usuario = tk.Button(
    ventana,
    text="Registrar Usuario",
    width=25,
    height=2,
    command=registrar_usuario
)
btn_usuario.pack(pady=10)

btn_membresia = tk.Button(
    ventana,
    text="Registrar Membresía",
    width=25,
    height=2,
    command=registrar_membresia
)
btn_membresia.pack(pady=10)

btn_consultar = tk.Button(
    ventana,
    text="Consultar Membresías",
    width=25,
    height=2,
    command=consultar_membresias
)
btn_consultar.pack(pady=10)

btn_pago = tk.Button(
    ventana,
    text="Registrar Pago",
    width=25,
    height=2,
    command=registrar_pago
)
btn_pago.pack(pady=10)

btn_salir = tk.Button(
    ventana,
    text="Salir",
    width=25,
    height=2,
    command=ventana.destroy
)
btn_salir.pack(pady=10)

ventana.mainloop()  