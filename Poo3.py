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

    # Se define el constructor de la clase
    # Este metodo se ejecuta automaticamente cuando se crea un objeto
    # self representael objeto actual
    # nombre recibe el nombre del perro
    # raza recibe la raza del perro
    def __init__(self, nombre, raza):

        # Se crea el atributo nombre dentro del objeto
        # self.nombre pertenece al objeto
        # Se almacena el valor recibido en el parametro nombre
        self.nombre =nombre

        # Se crea el atributo nombre dentro del objeto
        # self.raza pertenece al objeto
        # Se almacena el valor recibido en el parametro raza
        self.raza = raza



    