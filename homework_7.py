#crea un programa que pida al usuario el ancho y la altura de un triangulo 
#rectangulo, y calcule la hipotenusa usando el teorema de pitagoras
#hipotenusa= raiz cuadrada (ancho^2 + altura^2)
#al final, muestra el resultado en pantalla 
#antes de empazar:
#para calcular raices cuadradas, python necesita una libreria llamada math,
#que contiene funciones matematicas.
#dentro de esa libreria esta la funcion math.sqrt(),que significa 
#square root(raiz cuadrada)

import math
a = int(input("Ancho: "))
b = int(input("Altura: "))
hipotenusa = math.sqrt(a**2 + b**2)
print(f"Un triángulo con ancho {a} y altura {b} tiene hipotenusa de longitud {hipotenusa}")