# 14. Escribir la funcion titulo(), la cual recibe un string y lo retorna
# convirtiendo la primera letra de cada palabra a mayuscula y las demas letras
# a minuscula, dejando inalterados los demas caracteres. El separador de
# palabras es el espacio. Agregar doctests para probar la funcion.

def titulo(texto):
    """
    >>> titulo("hola mundo")
    'Hola Mundo'
    >>> titulo("PYTHON ES FACIL")
    'Python Es Facil'
    >>> titulo("sENA aDSI")
    'Sena Adsi'
    >>> titulo("hola, como estas?")
    'Hola, Como Estas?'
    >>> titulo("  dos  espacios ")
    '  Dos  Espacios '
    >>> titulo("")
    ''
    """
    palabras = texto.split(" ")
    resultado = []
    for p in palabras:
        if p != "":
            p = p[0].upper() + p[1:].lower()
        resultado.append(p)
    return " ".join(resultado)

import doctest
doctest.testmod(verbose=True)
