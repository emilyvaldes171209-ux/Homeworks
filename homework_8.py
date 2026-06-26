# Crea un programa que pida al usuario una altura (número de líneas) y dibuje un árbol o pirámide formado
# por asteriscos (*) y espacios en blanco.
# La pirámide debe estar centrada y su altura debe coincidir con el número introducido por el usuario.
# Por ejemplo, si el usuario introduce 4, el resultado debe ser:
#    *
#   ***
#  *****
# *******


altura = int(input('Introduce la altura de la pirámide: '))

for i in range(1, altura + 1):
    espacios = ' ' * (altura - i)
    asteriscos = '*' * (2 * i - 1)
    print(espacios + asteriscos)