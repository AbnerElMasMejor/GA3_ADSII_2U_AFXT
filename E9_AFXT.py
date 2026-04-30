#AFXT
# Bucles Python
# Ejercicio 9

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Solicitar un numero entero positivo al usuario
num = int(input("Introduce un número entero positivo: "))
# Mostrar en pantalla la cuenta atras de el numero ingresado hasta 0
for i in range(num, -1, -1):
    print(i, end=", ")