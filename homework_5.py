#Crea un programa en Python que haga que el ordenador elija un número al azar y el usuario tenga que
#adivinarlo.
#Cada vez que el usuario escriba un número, el programa debe responder con uno de los siguientes mensajes:
#• “Demasiado pequeño ” si el número introducido es menor que el número secreto.
#• “Demasiado grande ” si el número introducido es mayor.
#• “¡Felicidades, adivinaste el número!” si el número es correcto.
#Además, el programa debe mostrar cuántos intentos ha necesitado el usuario para acertar.

import random 
numero_secreto = random.randint(1, 100)  
#print(numero_secreto)
intentos = 20
while intentos > 0:
    intento = int(input("Adivina el número (entre 1 y 100): "))
    intentos -= 1
    if intento < numero_secreto:
        print("Demasiado pequeño")
    elif intento > numero_secreto:
        print("Demasiado grande")
    else:
        print("¡Felicidades, adivinaste el número!")
        break