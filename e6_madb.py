#                  Ejercicio NO#6
#                       MADB
# Escribir una función que reciba una muestra de números en una
# lista y devuelva su media.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def me(simple):
    return sum(simple)/len(simple)
print(me([2.3,5.7,6.8,9.7,12.1,15.6]))