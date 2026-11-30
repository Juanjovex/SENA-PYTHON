# 9. Escribir un programa que cree un diccionario de traducción español-inglés. El usuario introducirá las palabras en español e inglés separadas por dos puntos, y cada par <palabra>:<traducción> separados por comas. El programa debe crear un diccionario con las palabras y sus traducciones. Después pedirá una frase en español y utilizará el diccionario para traducirla palabra a palabra. Si una palabra no está en el diccionario debe dejarla sin traducir.

traduccion = {}

datos = input("Ingrese las palabras y traducciones (ejemplo: hola:hello, casa:house): ")
pares = datos.split(",")

for par in pares:
    partes = par.strip().split(":")
    if len(partes) == 2:
        palabra = partes[0].strip().lower()
        significado = partes[1].strip()
        traduccion[palabra] = significado

frase = input("Ingrese una frase en español: ")
palabras = frase.split()

resultado = []

for palabra in palabras:
    clave = palabra.lower()
    if clave in traduccion:
        resultado.append(traduccion[clave])
    else:
        resultado.append(palabra)

print("Traducción:", " ".join(resultado))
