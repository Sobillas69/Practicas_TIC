import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1+num2
    messagebox.showinfo("SUMA", f"Resultado: {res}")
def restar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1-num2
    messagebox.showinfo("RESTA", f"Resultado: {res}")
def multiplicar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1*num2
    messagebox.showinfo("MULTIPLICA", f"Resultado: {res}")
def dividir():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1/num2
    messagebox.showinfo("DIVIDE", f"Resultado: {res}")
def raizPrimerNum():
    num1=float(caja_num1.get())
    res=math.sqrt(num1)
    messagebox.showinfo("RAIZ", f"Resultado: {res}")

#Crear Ventana
ventana = tk.Tk()
ventana.title("Calculadora")
etiqueta = tk.Label(ventana, text="Numero 1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta = tk.Label(ventana, text="Numero 2")
etiqueta.grid(row=0, column=1, padx=5, pady=2)

#Crear entradas de texto
caja_num1 = tk.Entry(ventana,width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)
caja_num2 = tk.Entry(ventana,width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)

#Crear Botones de operaciones
boton_sumar = tk.Button(ventana, text="Sumar", width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5, pady=5)
boton_restar = tk.Button(ventana, text="Restar", width=10, command=restar)
boton_restar.grid(row=2, column=1, padx=5, pady=5)
boton_multiplicar = tk.Button(ventana, text="Multiplicar", width=10, command=multiplicar)
boton_multiplicar.grid(row=3, column=0, padx=5, pady=5)
boton_dividir = tk.Button(ventana, text="Dividir", width=10, command=dividir)
boton_dividir.grid(row=3, column=1, padx=5, pady=5)
boton_raizNum1 = tk.Button(ventana, text="Raíz Cuadrada", width=10, command=raizPrimerNum)
boton_raizNum1.grid(row=4, column=0, padx=5, pady=5)

#Iniciar Interfaz Gráfica
ventana.mainloop()
