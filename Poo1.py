# JDSO

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)

# Fundamentos de POO en Python 

# Definición de la clase Carro
class Carro:
    # Método constructor para inicializar los atributos de la clase
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo


# Método para representar el objeto como una cadena
mi_carro = Carro("Toyota", "Corolla")

print(mi_carro.marca)  # Salida: Toyota
print(mi_carro.modelo)  # Salida: Corolla







