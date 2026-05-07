#                  Ejercicio NO#1
#                       MADB
# Escribir una función que muestre por pantalla el saludo
# ¡Hola amiga! cada vez que se la invoque.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def saludo():
    print("HOLA AMIGA")
    return
saludo()