#AFXT
# Bucles Python
# Ejercicio 8

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Solicitar un numero entero positivo al usuario
n = int(input("Introduce un numero entero positivo: "))
# Mostrar en pantalla todos los numero impares desde 1 hasta el numero ingresado
for i in range(1, n+1, 2):
    print(i, end=", ")