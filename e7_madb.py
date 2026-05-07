#                  Ejercicio NO#7
#                       MADB
# Escribir una función que reciba una muestra de números en una
# lista y devuelva otra lista con sus cuadrados.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def squere(*simple):
    list = []
    for i in simple:
        list.append(i**2)
    return list
print(squere(1,2,3,4,5))