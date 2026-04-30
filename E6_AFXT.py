#AFXT
# Bucles Python
# Ejercicio 6

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Solicitamos que el usuario ingrese una palabra
word = input("Introduce una palabra: ")
# Hacer que se muestre 10 veces
for i in range(10):
        print(word)