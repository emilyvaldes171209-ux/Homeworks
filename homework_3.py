#Escribe un programa que lea por teclado una cantidad y un porcentaje, y calcule cuál es ese porcentaje de la cantidad.
#Finalmente, muestra el resultado en pantalla.

cantidad = float(input("Introduce la cantidad: "))
porcentaje = float(input("Introduce el porcentaje: "))
resultado = cantidad * porcentaje / 100
print(f"{porcentaje}% de {cantidad} es {resultado}")




