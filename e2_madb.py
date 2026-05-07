#                  Ejercicio NO#2
#                       MADB
# Escribir una función a la que se le pase una cadena <nombre>
# y muestre por pantalla el saludo ¡hola <nombre>!.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def valor(nombre):
    print("Hola",  nombre , '!')
    return
valor("Alexander")
