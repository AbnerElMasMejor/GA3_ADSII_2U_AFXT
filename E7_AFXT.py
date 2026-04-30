#AFXT
# Bucles Python
# Ejercicio 7

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Solicitar la edad del usuario
edad = int(input("¿Cuántos años tienes? "))

# Tomar el rango de la edad ingresada
for i in range(edad):
    # Imprimir las veces segun la edad ingresada
    print("Has cumplido " + str(i+1) + " años")