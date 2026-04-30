#AFXT
# Bucles Python
# Ejercicio 5

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
# Mostramos un titulo para identificar el proposito del programa en consola
print("Puestos por Departamento(anidado)")
# Solicitamos al usuario de la cantidad total de departamentos a ingresar
# input() devuelve una cadena, asi que usamos int() para convertirlo a numero entero
departamentos = int(input("¿Cuántos departamentos hay?: "))
# Creamos una lista vacia donde almacenaremos los nombres de los departamentos
nombres_departamentos = []
# Iniciamos un bucle for que se repite una vez por cada departamento
for i in range(departamentos):

    # Solicitamos el nombre del departamento actual
    # Mostramos el numeros usando i + 1 (porque range empieza 0)
    nombre = input(f"Nombre del departamento #{i + 1}: ")

    # Agregamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append(nombre)

    # Solicitamos al usuario cuántos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuántos puestos tiene {nombre}?: "))

    # Mostramos un subtitulo antes de listar los puestos del departamento
    print(f"Puestos en {nombre}: ")