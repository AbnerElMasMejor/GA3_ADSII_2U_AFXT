#AFXT
# Bucles Python
# Ejercicio 3

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Mostramos un titulo descriptivo para que el usuario sepa que hace el programa
print("Simulacion de Logs de Error")

# Solicitamos al usuario cuantos errores desea simular
# Utilizamos input() para capturar el datos y lo convertimos a entero con int()
errores = int(input("¿Cuántos errores desea simular?: "))

# Iniciamos un bucle for que se repetira desde 1 hasta el numero ingresado por el usuario
# range (1, errores + 1) genera una secuencia del 1 al número indicado (inclusive)
for i in range(1, errores + 1):
    # En cada iteracion se imprime un mensaje de errir simulando con el numero de error
    # Utilizamos f-string para insertar dinamicamente el valor de 'i' en el texto
    print(f"[ERROR{i}] Fallo detectado en el sistema de base de datos.")