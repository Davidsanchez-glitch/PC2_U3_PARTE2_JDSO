# JDSO

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)

# Fundamentos de POO en Python
# Metodos de Instancia

# Se crea una clase llamada Perro
class Perro:

    # Se crea un metodo llamado ladrar
    # Un metodo es una funcion que esta adentro de una clase
    # self representa al objeto que ejecutara el metodo
    def ladrar(self):

        # Esta instruccion muestra el mensaje
        # En este caso representa el sonido que hace el perro
        print("Guau")

# Se crea un objeto llamado mi_perro
# a partir de la clase Perro
mi_perro = Perro()

# El objeto mi_perro ejecuta el metodo ladrar().
# Al ejecutarse se mostrara el mensaje "Guau"
mi_perro.ladrar()