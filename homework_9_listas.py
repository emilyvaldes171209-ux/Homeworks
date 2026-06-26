#Crea tres listas en Python e imprímelas en la terminal 
# para comprobar que se han creado correctamente:
#1. 2. 3. Primera lista: contiene 5 números aleatorios que se te ocurran.
#Segunda lista: contiene al menos 3 de tus juegos, películas
#  o canciones favoritas.
#Tercera lista: es una lista anidada que contiene 3 listas internas,
#  y cada una debe tener el nombre,
#apellido y edad de tres personas inventadas.

# Solución al ejercicio: crear y mostrar las tres listas
lista_numeros = [7, 2, 14, 9, 3]
lista_peliculas_favoritos = ["bojack horseman", "how to train your dragon", "Bohemian Rhapsody"]
lista_personas = [
    ["Ana", "García", 30],
    ["Luis", "Martín", 25],
    ["Sofía", "Ruiz", 22]
]

print("Primera lista (números):", lista_numeros)
print("Segunda lista (favoritos):", lista_peliculas_favoritos)
print("Tercera lista (personas):")
for persona in lista_personas:
    print(persona)