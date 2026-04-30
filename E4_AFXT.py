#AFXT
# Bucles Python
# Ejercicio 4

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Mostramos un titulo descriptivo para que el usuario sepa de que trata el programa
print("Carga de Servidores(anidado)")

# Solicitamos al usuario la cantidad de servidores que desea simular
# input() captura la entrada del usuario como texto, int() lo convierte a número entero
servidores = int(input("¿Cuántos servidores desea simular?: "))

# Solicitamos al usuario la cantidad de procesos por cada servidor
procesos = int(input("¿Cuántos procesos por servidor?: "))

# Iniciamos un bucle for para recorrer cada servidor, desde 1 hasta la cantidad indicada
for i in range(1, servidores + 1):

    # Mostramos el numero del servidor actual
    print(f"Servidor #{i}:")

    # Iniciamos un segundo bucle (anidado) para los procesos de cada servidor
    # Este bucle se ejecuta completo por cada iteracion del bucle exterior (cada servidor)
    for j in range(1, procesos + 1):
        # Mostramos un mensaje que indica que el proceso se esta cargando
        # Usamos sangria en el print para mostrar jerarquia visual
        print(f" Cargando proceso{j}...")