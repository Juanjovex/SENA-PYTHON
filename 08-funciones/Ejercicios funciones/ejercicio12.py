# 12. Escribir una funcion que, dado un string, retorne la longitud de la
# ultima palabra. Se considera que las palabras estan separadas por uno o mas
# espacios. Tambien podria haber espacios al principio o al final del string.

def largo_ultima_palabra(texto):
    palabras = texto.split()
    if len(palabras) == 0:
        return 0
    return len(palabras[-1])

frase = input("Ingrese una frase: ")
print("La ultima palabra tiene", largo_ultima_palabra(frase), "letras")
