# 4. Requerir al usuario que ingrese un numero entero e informar si es primo
# o no, utilizando una funcion booleana que lo decida.

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

numero = int(input("Ingrese un numero entero: "))
if es_primo(numero):
    print(numero, "es primo")
else:
    print(numero, "no es primo")
