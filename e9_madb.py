#                  Ejercicio NO#9
#                       MADB
# Escribir una función que calcule el máximo común divisor de dos
# números y otra que calcule el mínimo común múltiplo.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def cmd(n,m):
    rest = 0
    while(m > 0):
        rest = m
        m = n % m
        n = rest
    return n
def mcm(n,m):
    if n > m:
        greater = n
    else:
        greater = m
    while (greater % n !=0) or (greater % m!=0):
        greater += 1
    return  greater
print(cmd(24,36))
print(mcm(24,36))