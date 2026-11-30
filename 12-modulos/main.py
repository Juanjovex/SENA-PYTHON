"""
Modulos: son funcionalidades ya hechas para reutilizar.

en python hay muchos modulos, los podemos consultar aqui:
https://docs.python.org/3/py-modindex.html

podemos conseguir modulos que ya vienen en el lenguaje ,
modulos en internet, y tambien podemos crear muestros modulos


# importar modulo propio
#import mimodulo
#from mimodulo import holamundo
#print(mimodulo.holamundo("Carlos ADSO"))
#print(mimodulo.suma_digitos)

#print(holamundo("carlos adso"))

# modulo fecha

import datetime

print(datetime.date.today())

fecha_completa = datetime.datetime.now()

print(fecha_completa)
print(fecha_completa.year)
print(fecha_completa.month)
print(fecha_completa.day)

fecha_personalizada = fecha_completa.strftime("%d/%m/%y, %H:%M:%S")
print("Mi fecha personalizada es: ", fecha_personalizada)

print(datetime.datetime.now().timestamp())


# modulo de matematicas
import math

print("raiz cuadrada de 10 : ", math.sqrt(10))

print("numero pi: ", math.pi)

print("redondear: ", math.floor(6.234242))
"""

# modulo ramdon
import random

print("numero aleatorio entre 15 y 67: ", random.randint(15,67))