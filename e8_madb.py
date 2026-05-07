#                  Ejercicio NO#8
#                       MADB
# Escribir una función que reciba una muestra de números en una
# lista y devuelva un diccionario con su media, varianza y desviación
# típica.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)
def square(sample):
    list =[]
    for i in sample:
        list.append(i**2)
    return list
def statistics(sample):
    stat = {}
    stat['media'] = sum(sample) / len(sample)
    stat['varianza'] = sum(square(sample)) / len(sample) - stat['media'] ** 2
    stat['desviacion tipica'] = stat['varianza'] ** 0.5
    return stat
print(statistics([1, 2,3,4,5]))