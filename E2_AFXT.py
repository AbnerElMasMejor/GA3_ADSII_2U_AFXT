#AFXT
# Bucles Python
# Ejercicio 2

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Mostramos un titulo para identificar el programa
print("Registro de Tareas")
# Solicitamos al usuario cuantas tareas quiere ingresar
# Usamos int() para convertir la entrada de texto a número entero
cantidad = int(input("¿Cuántas tareas deseas ingresar?: "))
# Creamos una lista vacia llamada 'tareas' para almacenar los nombres de las tareas
tareas = []
# Iniciamos un bucle for que se repite desde 0 hasta (cantidad - 1)
for i in range(cantidad):
    #Mostramos el numero de tarea que se va a ingresar (usamos i + 1 para que empiece desde 1)
    # y solicitamos al usuario el nombre de la tarea
    tarea = input(f"Ingrese la tarea #{i + 1}: ")

    # Agregamos (append) la tarea a la lista de tareas
    tareas.append(tarea)
# Mostramos un mensaje indicando que vamos a imprimir todas las tareas ingresadas
print("Tareas registradas: ")

# Usamos otro bucle for para recorrer e imprimir las tareas ya guardadas en la lista
# len(tareas) devuelve la cantidad total de tareas ingresadas
for i in range (len(tareas)):
    # Imprimimos la tarea con su numero correspondiente (i + 1) y el contenido de la tarea
    print(f"Tarea{i + 1}: {tareas[i]}")