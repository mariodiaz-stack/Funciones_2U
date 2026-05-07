#                  Ejercicio NO#5
#                       MADB
# Escribir una función que calcule el área de un círculo y otra que
# calcule el volumen de un cilindro usando la primera función.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def circulo_area(radio):
    pi = 3.1416
    return pi*radio**2
def cilindro_volumen(radio, high):
    return circulo_area(radio)*high
print(cilindro_volumen(3,5))