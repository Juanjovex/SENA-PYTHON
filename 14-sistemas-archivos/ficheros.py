from io import open
import pathlib
import shutil

# abrir archivo 
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo = open(ruta, "a+")

#escribir en un archivo 
archivo.write("***********soy un texto metido desde python*******************\n")

#cerrar archivo
archivo.close()

#abrir archivo
ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
archivo_lectura = open(ruta, "r")

#leer contenido
#contenido = archivo_lectura.read()
#print(contenido)

#leer contenido y guardar en lista

lista = archivo_lectura.readlines()
archivo_lectura.close()

for frase in lista:
    print("- "+frase.upper())

# copiar archivo
"""
ruta_original=ruta = str(pathlib.Path().absolute()) + "/fichero_texto.txt"
ruta_nueva = ruta = str(pathlib.Path().absolute()) + "/fichero_copiado.txt"
shutil.copyfile(ruta_original, ruta_nueva)

#mover
ruta_original=ruta = str(pathlib.Path().absolute()) + "/fichero_copiado.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado_nuevo.txt"

shutil.move(ruta_original, ruta_nueva)
"""

#iliminar
import os

ruta_nueva = str(pathlib.Path().absolute()) + "/fichero_copiado_nuevo.txt"
os.remove(ruta_nueva)



