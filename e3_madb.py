#                  Ejercicio NO#3
#                       MADB
#Escribir una función que reciba un número entero positivo y
# devuelva su factorial.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def factorial(n):
    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp
print(factorial(5))
