# 6. Escribir un programa que pida al usuario una palabra y muestre por
# pantalla el numero de veces que contiene cada vocal.

palabra = input("Ingrese una palabra: ")
palabra = palabra.lower()

vocales = ["a", "e", "i", "o", "u"]
for vocal in vocales:
    cont = 0
    for letra in palabra:
        if letra == vocal:
            cont = cont + 1
    print("La vocal", vocal, "aparece", cont, "veces")
