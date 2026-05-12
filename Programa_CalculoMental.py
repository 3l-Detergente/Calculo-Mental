import random as rng
from tkinter import *

op_actual = None
num1_actual = None
num2_actual = None

def operacion():
    x = rng.randint(1,3)
    if x == 1:
        return "+"
    elif x == 2:
        return "-"
    elif x == 3:
        return "x"

def numero1(oper):
    a = rng.randint(1,100)
    x = rng.randint(1,12)
    if oper == "+" or oper == "-":
        return a
    if oper == "x":
        return x
    
def numero2(oper):
    b = rng.randint(1,100)
    y = rng.randint(1,12)
    if oper == "+" or oper == "-":
        return b
    if oper == "x":
        return y
    
def resultado(oper, num1, num2):
    if oper == "+":
        return num1 + num2
    if oper == "-":
        return abs(num1 - num2)
    if oper == "x":
        return num1*num2

def ejercicio(oper,num1,num2):
  if oper == "+":
    return str(num1)+" + "+str(num2)
  elif oper == "-" and num1>num2:
    return str(num1)+" - "+str(num2)
  elif oper == "-" and num1<num2:
    return str(num2)+" - "+str(num1)
  elif oper == "x":
    return str(num1)+" x "+str(num2) 

def generar1():
    global op_actual, num1_actual, num2_actual
    op_actual = operacion()
    num1_actual = numero1(op_actual)
    num2_actual = numero2(op_actual)
    texto.config(text=ejercicio(op_actual, num1_actual, num2_actual))
    valor.config(text="Resultado") 

def generar2():
    if op_actual is not None:
        valor.config(text=str(resultado(op_actual, num1_actual, num2_actual)))


pantalla = Tk()
pantalla.title("Calculo Mental")
pantalla.geometry("1000x700")

texto = Label(pantalla, text="Click to Start", font=('Arial', 60))
texto.pack(pady=20)

valor = Label(pantalla, text="Resultado", font=('Arial', 60))
valor.pack(pady=30)

boton = Button(pantalla, text="Reroll",font=('Arial', 40))
boton.config(command=generar1)
boton.pack(padx=20 ,pady=60)

boton2 = Button(pantalla, text="Show", font=('Arial', 40))
boton2.config(command=generar2)
boton2.pack(padx=40,pady=65)

pantalla.mainloop()