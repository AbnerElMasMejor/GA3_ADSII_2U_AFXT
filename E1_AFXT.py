#AFXT
# Bucles Python
# Ejercicio 1
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("Abner")
print(Fore.LIGHTYELLOW_EX + titulo + Style.RESET_ALL)
print(titulo)

print(Fore.LIGHTGREEN_EX)
print("REGISTRO ASISTENCIA")
#Pedimos la cantidad de empleados
total_empleados = int(input("Ingrese el número de empleados a registrar: "))
# Inicializamos el contador
contador = 0
# Lista para almacenar los nombres
asistentes = []

# Iniciar el bucle while
while contador < total_empleados:
    # Solicitamos el nombre
    nombre = input(f"Ingrese el nombre del empleado #{contador + 1}: ")

    # Agregamos a la lista
    asistentes.append(nombre)

    # Confiramación de registro
    print(f"{nombre} ha sido registrado.")

    #Incrementamos el contador
    contador += 1

#Mostramos los empleados registrados
print("\nListado Completo:")
for persona in asistentes:
    print("- " + persona)