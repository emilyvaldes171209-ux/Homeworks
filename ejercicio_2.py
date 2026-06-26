#Crea un programa que tenga tres números y:
#- Muestre cuál es el más grande.
#- Muestre cuál es el más pequeño.
#- Calcule la diferencia entre el mayor y el menor, pero usando abs() por si el resultado es negativo.
#- Finalmente, redondee la diferencia si tiene decimales.
a = 8
b = 15 
c = 3

mayor = max(a, b, c)
menor = min(a, b, c)
diferencia = abs(mayor - menor)
diferencia_redondeada = round(diferencia)

print(f"Mayor: {mayor}")
print(f"Menor: {menor}")
print(f"Diferencia (abs): {diferencia}")
print(f"Diferencia redondeada: {diferencia_redondeada}")


