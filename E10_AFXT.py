#AFXT
# Bucles Python
# Ejercicio 10
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Solicitar los siguientes datos al usuario
amount = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual?"))
years = int(input("¿Años?"))

# Mostrar el capital obtenido en la inversion(cada año que dura la inversion)
for i in range(years):
    amount *= 1 + interes / 100
    print("Capital tras " + str(i+1) + " años: " + str(round(amount, 2)))