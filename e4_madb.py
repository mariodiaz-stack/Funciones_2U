#                  Ejercicio NO#4
#                       MADB
#Escribir una función que calcule el total de una factura tras
#aplicarle el IVA. La función debe recibir la cantidad sin IVA
#y el porcentaje de IVA a aplicar, y devolver el total de la
# factura. Si se invoca la función sin pasarle el porcentaje de
# IVA, deberá aplicar un 21%.
import pyfiglet
titulo = pyfiglet.figlet_format("ALEXANDER")
from colorama import Fore, init
init()
print(Fore.YELLOW + titulo)

def valor(amout,vat=21):
    return amout + amout*vat/100
print(valor(1000))