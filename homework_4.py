#ejercicio 1 if-elif-else
# crea un problema que informe al usuario sobre el coste de una atraccion turistica 
# segun el mes actual.
#el programa debe preguntar al usuario cual es el numero del mes (1-12)
#y mostrar el precio correspondiente segun las sigueintes reglas 


mes = input("Introduce el número del mes actual (01-12): ")

if mes in ("01" or "02" or "03" or "04" or "05" or "06" or "07" or "08" or "09" or "10" or "11" or "12"):
       print("Mes inválido: introduce un número entre 01 y 12")
   
else:
      if mes in ("01" or "02"):
            print("Coste: 150")
      elif mes in ("03" or "04"):
            print("Coste: 199")
      elif mes in ("05" or "06"):
            print("Coste: 249")
      elif mes in ("07" or "08" or "09"):
            print("Coste: 299")
      elif mes in ("10"):
            print("Coste: 249")
      elif mes in ("11" or "12"):
            print("Coste: 199")


#por la profesora:
print("Coste atracción turística")
mes = int(input("Introduce el número de mes (1-12): "))

if mes == 1 or mes == 2:
    print("Precio: 150 $")
elif mes == 3 or mes == 4:
    print("Precio: 199 $")
elif mes == 5 or mes == 6:
    print("Precio: 249 $")
elif mes == 7 or mes == 8 or mes == 9:
    print("Precio: 299 $")
elif mes == 10:
    print("Precio: 249 $")
elif mes == 11 or mes == 12:
    print("Precio: 199 $")
else:
    print("Introduce un número de mes válido (1-12)")



#ejercicio 2
import math

a = int(input("Ancho: "))
b = int(input("Altura: "))


hipotenusa = math.sqrt(a**2 + b**2)

print(f"Un triángulo con ancho {a} y altura {b} tiene hipotenusa de longitud {hipotenusa:.2f}")

#MI EJERCICIO CORREJIDO POR LA PROFESORA, IN 

mes = input("Introduce el número del mes actual (01-12): ")

if mes in ("01", "02"):
    print("Coste: 150 $")
elif mes in ("03", "04"):
    print("Coste: 199 $")
elif mes in ("05", "06"):
    print("Coste: 249 $")
elif mes in ("07", "08", "09"):
    print("Coste: 299 $")
elif mes == "10":
    print("Coste: 249 $")
elif mes in ("11", "12"):
    print("Coste: 199 $")
else:
    print("Mes inválido: introduce un número entre 01 y 12")
    