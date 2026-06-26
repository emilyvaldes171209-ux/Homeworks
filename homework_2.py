#Pide al usuario tres números diferentes y guárdalos en las variables a, b y c.
#Después, el programa debe comprobar cuál de los tres es el mayor:
#Primero mira si el mayor es a.
#Luego mira si el mayor es b.
#Y por último, si el mayor es c.
#Muestra en pantalla si cada uno es o no el mayor.
#"""
#Pide al usuario su nombre y su edad.
#Usa un condicional para:
#    -Indicar si es mayor de edad (edad > 18).
#    - Indicar si tiene exactamente 18 años.
#    - Indicar si es menor de edad (edad < 18).
#    y muestralo por el terminal 
#"""

a= int(input("introduce el primer numero: "))
b= int(input("introduce el segundo numero: "))
c= int(input("introduce el tercer numero "))
if a > b and a > c:
    print(f"El numero {a} es el mayor")
else:
    print(f"El numero {a} no es el mayor")
if b > a and b > c:
    print(f"El numero {b} es el mayor")
else:
    print(f"El numero {b} no es el mayor")
if c > a and c > b:
    print(f"El numero {c} es el mayor")
else:
    print(f"El numero {c} no es el mayor")

print()

#""""""
nombre = input("introduzca su nombre: ")
edad = int(input("introduzca su edad: "))
if edad < 18:
    print(f"eres menor de edad")
else:
    if edad >= 18 or edad == 18:
        print(f"eres mayor de edad")

print()

nombre = input("introduzca su nombre: ")
edad = int(input("introduzca su edad: "))
if edad < 18:
    print(f"eres menor de edad")
else:
    if edad >= 18 or edad == 18:
        print(f"eres mayor de edad")


#CORRECCION DIFERENTES FORMAS DE HACERLO 

a = int (input("introduce numero a: "))
b = int (input("introduce numero b: "))
c = int (input("introduce numero c: "))

if a>b:
    if a>c:
        print("El numero mayor es a")
    else:
        print("El numero mayor es c")
else: 
    if b>c:
        print("el numero mayor es b")
    else:
        print("el nuemro mayor es c")

