# JDSO

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)

# Fundamentos de POO en Python 
# Atributos 

# Se crea una clase llamada Perro
# La clase es una plantilla para crear objetos de tipo Perro
class Perro:

    # Se crea un metodo llamado ladrar.
    # Un método es una función que esta dentro de una clase.
    # Self representa al objeto que ejecutará el método 
    def ladrar(self):

        # Esta instrucción muestra un mensaje en pantalla.
        # En este caso, representa el sonido que hace el perro.
        print ("Guau")


    