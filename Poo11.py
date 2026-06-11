# JDSO

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")

print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)

# Fundamentos de POO en Python

# Se crea una clase llamada CuentaBancaria.
# Esta clase servirá como plantilla para crear objetos
# que representen cuentas bancarias.
class CuentaBancaria:

    # Constructor de la clase.
    # Se ejecuta automáticamente cuando se crea un objeto.
    # saldo es un dato que recibirá el objeto.
    def __init__(self, saldo):

        # Se crea un atributo privado llamado __saldo.
        # Los dos guiones bajos indican encapsulamiento.
        # El saldo queda protegido dentro del objeto.
        self.__saldo = saldo

    # Se crea un método llamado mostrar_saldo.
    # Este método permitirá visualizar el saldo almacenado.
    def mostrar_saldo(self):

        # Muestra el valor del atributo privado __saldo.
        print(self.__saldo)